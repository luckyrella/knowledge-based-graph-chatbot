"""
Persistent Vector Database Store (SQLite + NumPy float32 BLOBs)
==============================================================
Lightweight, zero-bloat vector database designed for reliable local and
cloud (Render / Python 3.14) deployment without heavy native dependencies.

Features:
- Stores document text, structured metadata, content hashes, and L2-normalized
  float32 embedding vectors in SQLite.
- Enforces embedding-space consistency (provider + model + dimensionality) so
  vectors from different models are never mixed in the same search index.
- Idempotent incremental upserts keyed by `doc_id` and SHA-256 `content_hash`.
- Vectorized cosine similarity search (dot product on unit-normalized vectors)
  with optional metadata filters (`source_type`, `node_type`).
- Built-in Reciprocal Rank Fusion (RRF) helper for hybrid retrieval.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np


@dataclass
class VectorDocument:
    """A single indexable knowledge chunk stored in the vector database."""
    doc_id: str
    title: str
    content: str
    source_type: str = "knowledge_graph"
    source_id: str = ""
    node_type: str = ""
    url: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def content_hash(self) -> str:
        payload = f"{self.title}\n{self.content}\n{json.dumps(self.metadata, sort_keys=True)}"
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:24]


def l2_normalize(vector: Sequence[float] | np.ndarray) -> np.ndarray:
    """Return a unit-normalized float32 vector (safe for zero vectors)."""
    arr = np.asarray(vector, dtype=np.float32)
    norm = float(np.linalg.norm(arr))
    if norm > 0.0:
        arr = arr / norm
    return arr


def l2_normalize_matrix(matrix: np.ndarray) -> np.ndarray:
    """Row-wise L2 normalization for a 2D float32 matrix."""
    arr = np.asarray(matrix, dtype=np.float32)
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms = np.where(norms > 0.0, norms, 1.0)
    return arr / norms


def reciprocal_rank_fusion(
    ranked_lists: Sequence[List[Dict[str, Any]]],
    k: int = 60,
    top_k: int = 5,
    weights: Optional[Sequence[float]] = None,
) -> List[Dict[str, Any]]:
    """
    Combine multiple ranked retrieval result lists using Reciprocal Rank Fusion.

    Each input list contains dicts with at least `doc_id`. Higher fused `rrf_score`
    indicates stronger consensus across retrievers.
    """
    if weights is None:
        weights = [1.0] * len(ranked_lists)

    scores: Dict[str, float] = {}
    docs: Dict[str, Dict[str, Any]] = {}

    for weight, results in zip(weights, ranked_lists):
        for rank, item in enumerate(results, start=1):
            doc_id = item["doc_id"]
            scores[doc_id] = scores.get(doc_id, 0.0) + (weight / (k + rank))
            if doc_id not in docs or item.get("score", 0.0) > docs[doc_id].get("score", 0.0):
                docs[doc_id] = dict(item)

    ordered = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)[:top_k]
    fused: List[Dict[str, Any]] = []
    for doc_id, rrf_score in ordered:
        entry = dict(docs[doc_id])
        entry["rrf_score"] = round(float(rrf_score), 6)
        fused.append(entry)
    return fused


class SQLiteVectorStore:
    """Persistent SQLite-backed vector database with NumPy cosine search."""

    def __init__(self, db_path: str | Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._cache_key: Optional[Tuple[str, str, int, str]] = None
        self._cache_rows: List[Dict[str, Any]] = []
        self._cache_matrix: Optional[np.ndarray] = None
        self._init_schema()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(str(self.db_path), timeout=15)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS vector_documents (
                    doc_id TEXT PRIMARY KEY,
                    source_type TEXT NOT NULL,
                    source_id TEXT NOT NULL,
                    node_type TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    url TEXT NOT NULL DEFAULT '',
                    metadata_json TEXT NOT NULL DEFAULT '{}',
                    content_hash TEXT NOT NULL,
                    embedding_provider TEXT NOT NULL,
                    embedding_model TEXT NOT NULL,
                    embedding_dim INTEGER NOT NULL,
                    embedding_blob BLOB NOT NULL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_vec_provider_model
                ON vector_documents (embedding_provider, embedding_model, embedding_dim)
                """
            )
            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_vec_source_type
                ON vector_documents (source_type, node_type)
                """
            )
            conn.commit()

    def _invalidate_cache(self) -> None:
        self._cache_key = None
        self._cache_rows = []
        self._cache_matrix = None

    def get_existing_hashes(
        self,
        provider: str,
        model: str,
        dim: int,
    ) -> Dict[str, str]:
        """Return {doc_id: content_hash} for records already indexed in this space."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT doc_id, content_hash FROM vector_documents
                WHERE embedding_provider = ? AND embedding_model = ? AND embedding_dim = ?
                """,
                (provider, model, int(dim)),
            ).fetchall()
        return {row["doc_id"]: row["content_hash"] for row in rows}

    def upsert_documents(
        self,
        documents: Sequence[VectorDocument],
        embeddings: Sequence[Sequence[float] | np.ndarray],
        provider: str,
        model: str,
    ) -> int:
        """
        Insert or update documents along with their L2-normalized embeddings.
        Returns the number of upserted rows.
        """
        if len(documents) != len(embeddings):
            raise ValueError(
                f"Document count ({len(documents)}) must match embedding count ({len(embeddings)})."
            )
        if not documents:
            return 0

        rows_to_write = []
        for doc, vec in zip(documents, embeddings):
            norm_vec = l2_normalize(vec)
            rows_to_write.append(
                (
                    doc.doc_id,
                    doc.source_type,
                    doc.source_id or doc.doc_id,
                    doc.node_type,
                    doc.title,
                    doc.content,
                    doc.url,
                    json.dumps(doc.metadata, ensure_ascii=False),
                    doc.content_hash,
                    provider,
                    model,
                    int(norm_vec.shape[0]),
                    norm_vec.astype(np.float32).tobytes(),
                )
            )

        with self._connect() as conn:
            conn.executemany(
                """
                INSERT INTO vector_documents (
                    doc_id, source_type, source_id, node_type, title, content,
                    url, metadata_json, content_hash,
                    embedding_provider, embedding_model, embedding_dim, embedding_blob
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(doc_id) DO UPDATE SET
                    source_type = excluded.source_type,
                    source_id = excluded.source_id,
                    node_type = excluded.node_type,
                    title = excluded.title,
                    content = excluded.content,
                    url = excluded.url,
                    metadata_json = excluded.metadata_json,
                    content_hash = excluded.content_hash,
                    embedding_provider = excluded.embedding_provider,
                    embedding_model = excluded.embedding_model,
                    embedding_dim = excluded.embedding_dim,
                    embedding_blob = excluded.embedding_blob,
                    updated_at = CURRENT_TIMESTAMP
                """,
                rows_to_write,
            )
            conn.commit()

        self._invalidate_cache()
        return len(rows_to_write)

    def delete_by_source(self, source_type: str) -> int:
        """Delete all vectors belonging to a specific source_type."""
        with self._connect() as conn:
            cur = conn.execute(
                "DELETE FROM vector_documents WHERE source_type = ?",
                (source_type,),
            )
            conn.commit()
            deleted = cur.rowcount
        self._invalidate_cache()
        return deleted

    def clear(self) -> int:
        """Delete all vectors from the store."""
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM vector_documents")
            conn.commit()
            deleted = cur.rowcount
        self._invalidate_cache()
        return deleted

    def clear_other_spaces(self, provider: str, model: str, dim: int) -> int:
        """Remove vectors from obsolete providers/models/dimensions."""
        with self._connect() as conn:
            cur = conn.execute(
                """
                DELETE FROM vector_documents
                WHERE NOT (
                    embedding_provider = ? AND embedding_model = ? AND embedding_dim = ?
                )
                """,
                (provider, model, int(dim)),
            )
            conn.commit()
            deleted = cur.rowcount
        self._invalidate_cache()
        return deleted

    def _load_matrix(
        self,
        provider: str,
        model: str,
        dim: int,
        source_type: Optional[str] = None,
        node_types: Optional[Sequence[str]] = None,
    ) -> Tuple[List[Dict[str, Any]], Optional[np.ndarray]]:
        filter_key = f"{source_type or '*'}|{','.join(sorted(node_types)) if node_types else '*'}"
        cache_key = (provider, model, int(dim), filter_key)
        if self._cache_key == cache_key and self._cache_matrix is not None:
            return self._cache_rows, self._cache_matrix

        sql = """
            SELECT doc_id, source_type, source_id, node_type, title, content,
                   url, metadata_json, embedding_blob
            FROM vector_documents
            WHERE embedding_provider = ? AND embedding_model = ? AND embedding_dim = ?
        """
        params: List[Any] = [provider, model, int(dim)]

        if source_type:
            sql += " AND source_type = ?"
            params.append(source_type)

        if node_types:
            placeholders = ",".join("?" for _ in node_types)
            sql += f" AND node_type IN ({placeholders})"
            params.extend(node_types)

        with self._connect() as conn:
            raw_rows = conn.execute(sql, params).fetchall()

        if not raw_rows:
            return [], None

        rows: List[Dict[str, Any]] = []
        vectors: List[np.ndarray] = []
        for r in raw_rows:
            vec = np.frombuffer(r["embedding_blob"], dtype=np.float32)
            if vec.shape[0] != int(dim):
                continue
            vectors.append(vec)
            try:
                metadata = json.loads(r["metadata_json"])
            except Exception:
                metadata = {}
            rows.append(
                {
                    "doc_id": r["doc_id"],
                    "source_type": r["source_type"],
                    "source_id": r["source_id"],
                    "node_type": r["node_type"],
                    "title": r["title"],
                    "content": r["content"],
                    "url": r["url"],
                    "metadata": metadata,
                }
            )

        if not vectors:
            return [], None

        matrix = l2_normalize_matrix(np.vstack(vectors))
        self._cache_key = cache_key
        self._cache_rows = rows
        self._cache_matrix = matrix
        return rows, matrix

    def search(
        self,
        query_vector: Sequence[float] | np.ndarray,
        provider: str,
        model: str,
        top_k: int = 5,
        min_score: float = 0.0,
        source_type: Optional[str] = None,
        node_types: Optional[Sequence[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Return the top-K most similar documents using cosine similarity.
        Strictly filters to matching (provider, model, dim).
        """
        q = l2_normalize(query_vector)
        dim = int(q.shape[0])
        rows, matrix = self._load_matrix(
            provider=provider,
            model=model,
            dim=dim,
            source_type=source_type,
            node_types=node_types,
        )
        if matrix is None or not rows:
            return []

        scores = matrix @ q
        k = min(top_k, len(rows))
        top_indices = np.argpartition(scores, -k)[-k:]
        top_indices = top_indices[np.argsort(scores[top_indices])[::-1]]

        results: List[Dict[str, Any]] = []
        for idx in top_indices:
            score = float(scores[idx])
            if score < min_score:
                continue
            item = dict(rows[idx])
            item["score"] = round(score, 4)
            results.append(item)
        return results

    def stats(self) -> Dict[str, Any]:
        """Return summary statistics about the vector database."""
        with self._connect() as conn:
            total = conn.execute("SELECT COUNT(*) FROM vector_documents").fetchone()[0]
            spaces = conn.execute(
                """
                SELECT embedding_provider, embedding_model, embedding_dim, COUNT(*) as count
                FROM vector_documents
                GROUP BY embedding_provider, embedding_model, embedding_dim
                """
            ).fetchall()
            by_source = conn.execute(
                """
                SELECT source_type, COUNT(*) as count
                FROM vector_documents
                GROUP BY source_type
                """
            ).fetchall()
            by_node = conn.execute(
                """
                SELECT node_type, COUNT(*) as count
                FROM vector_documents
                WHERE node_type != ''
                GROUP BY node_type
                ORDER BY count DESC
                """
            ).fetchall()

        return {
            "backend": "sqlite_numpy",
            "db_path": str(self.db_path),
            "total_documents": int(total),
            "embedding_spaces": [
                {
                    "provider": r["embedding_provider"],
                    "model": r["embedding_model"],
                    "dim": int(r["embedding_dim"]),
                    "count": int(r["count"]),
                }
                for r in spaces
            ],
            "by_source_type": {r["source_type"]: int(r["count"]) for r in by_source},
            "by_node_type": {r["node_type"]: int(r["count"]) for r in by_node},
        }
