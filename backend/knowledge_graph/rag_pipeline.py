"""
KG-RAG Semantic Retrieval, Vector Indexing & LLM Generation Pipeline
====================================================================
Enhances the deterministic Knowledge Graph QA pipeline with:
1. Embedding-based semantic retrieval (`gemini-embedding-001` via `google-genai`,
   with automatic offline TF-IDF vector fallback).
2. Persistent Vector Database integration (`SQLiteVectorStore`).
3. Hybrid retrieval combining dense vector search + lexical TF-IDF via RRF.
4. LLM-based grounded answer generation (`gemini-2.5-flash` via `google-genai`)
   with strict anti-hallucination prompting and graceful fallback.
5. Structured source citations `[1]`, `[2]`, ... linked back to KG nodes,
   study materials, and campus notices.
"""
from __future__ import annotations

import logging
import os
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from .vector_store import (
    SQLiteVectorStore,
    VectorDocument,
    l2_normalize,
    reciprocal_rank_fusion,
)

logger = logging.getLogger(__name__)

# Map KG node types to relevant web portal URLs for clickable citations
NODE_TYPE_URLS: Dict[str, str] = {
    "College": "/about",
    "Management": "/management",
    "Department": "/departments",
    "HOD": "/departments",
    "Building": "/facilities",
    "Room": "/facilities",
    "Lab": "/facilities",
    "Program": "/departments",
    "Semester": "/departments",
    "Subject": "/departments",
    "Faculty": "/faculty",
    "ResearchArea": "/faculty",
    "Course": "/admissions",
    "Fee": "/admissions",
    "Admission": "/admissions",
    "Placement": "/placements",
    "Recruiter": "/placements",
    "Facility": "/facilities",
    "Scholarship": "/admissions",
    "Event": "/clubs",
    "Club": "/clubs",
    "AcademicSystem": "/about",
    "StudyMaterial": "/student",
    "Notice": "/student",
}

EXCLUDED_KEYS = {"id", "image", "photo", "avatar", "icon", "color"}


def _flatten_data(value: Any, max_chars: int = 1200) -> str:
    """Turn nested dicts/lists from KG node data into clean readable text."""
    parts: List[str] = []

    def _walk(obj: Any, prefix: str = "") -> None:
        if obj is None or obj == "":
            return
        if isinstance(obj, dict):
            for k, v in obj.items():
                if str(k).lower() in EXCLUDED_KEYS:
                    continue
                label = f"{prefix}{str(k).replace('_', ' ').title()}: " if not isinstance(v, (dict, list)) else ""
                if isinstance(v, dict):
                    _walk(v, prefix=f"{str(k).replace('_', ' ').title()} - ")
                elif isinstance(v, list):
                    if all(not isinstance(x, (dict, list)) for x in v):
                        joined = ", ".join(str(x) for x in v if x is not None)
                        if joined:
                            parts.append(f"{prefix}{str(k).replace('_', ' ').title()}: {joined}")
                    else:
                        for item in v[:12]:
                            _walk(item, prefix=f"{str(k).replace('_', ' ').title()} - ")
                else:
                    parts.append(f"{label}{v}")
        elif isinstance(obj, list):
            for item in obj[:12]:
                _walk(item, prefix=prefix)
        else:
            parts.append(f"{prefix}{obj}")

    _walk(value)
    text = " | ".join(p for p in parts if p.strip())
    return text[:max_chars]


def build_documents_from_graph(graph) -> List[VectorDocument]:
    """
    Convert all Knowledge Graph nodes and their 1-hop relationship context
    into rich, self-contained VectorDocument chunks for semantic retrieval.
    """
    if graph is None:
        return []

    documents: List[VectorDocument] = []

    for node_id, attrs in graph.nodes(data=True):
        node_type = attrs.get("node_type", "Entity")
        data = attrs.get("data", {}) or {}

        # Derive a human-readable title
        title = (
            data.get("name")
            or data.get("title")
            or (f"{node_type}: {node_id.replace('_', ' ').title()}")
        )
        if node_type == "Fee":
            title = "College Fee Structure (B.Tech, M.Tech, MBA)"
        elif node_type == "Admission":
            title = "Admissions Process & Eligibility (B.Tech, M.Tech, MBA)"
        elif node_type == "Placement":
            title = "Campus Placements & Statistics"
        elif node_type == "Management":
            title = "College Management & Leadership"
        elif node_type == "AcademicSystem":
            title = "Academic System & Regulations"
        elif node_type == "HOD" and data.get("department"):
            title = f"HOD of {data['department']} — {data.get('name', 'N/A')}"

        # Flatten node attributes
        details = _flatten_data(data, max_chars=1000)

        # Enrich with immediate neighbor context (1-hop triples)
        relations: List[str] = []
        for _, nbr, edge_data in list(graph.out_edges(node_id, data=True))[:8]:
            rel = edge_data.get("relationship", "related_to").replace("_", " ")
            nbr_data = graph.nodes[nbr].get("data", {}) or {}
            nbr_name = nbr_data.get("name") or nbr
            relations.append(f"{rel} {nbr_name}")
        for nbr, _, edge_data in list(graph.in_edges(node_id, data=True))[:6]:
            rel = edge_data.get("relationship", "related_to").replace("_", " ")
            nbr_data = graph.nodes[nbr].get("data", {}) or {}
            nbr_name = nbr_data.get("name") or nbr
            relations.append(f"{nbr_name} {rel}")

        rel_text = f"Relationships: {'; '.join(relations)}" if relations else ""

        content_parts = [f"Type: {node_type}", f"Title: {title}"]
        if details:
            content_parts.append(details)
        if rel_text:
            content_parts.append(rel_text)
        content = ". ".join(content_parts)

        documents.append(
            VectorDocument(
                doc_id=f"kg:{node_id}",
                title=str(title),
                content=content,
                source_type="knowledge_graph",
                source_id=str(node_id),
                node_type=str(node_type),
                url=NODE_TYPE_URLS.get(node_type, "/"),
                metadata={
                    "node_id": str(node_id),
                    "node_type": str(node_type),
                    "department": data.get("department") or data.get("short") or "",
                },
            )
        )

    return documents


def build_documents_from_db(app=None) -> List[VectorDocument]:
    """Extract StudyMaterial and Notice rows into VectorDocument chunks."""
    docs: List[VectorDocument] = []
    try:
        from models.material import StudyMaterial
        from models.notice import Notice

        for m in StudyMaterial.query.all():
            sem_txt = f"Semester {m.semester}" if m.semester else ""
            content = (
                f"Type: StudyMaterial. Title: {m.title}. Subject: {m.subject}. "
                f"Department: {m.department}. {sem_txt}. "
                f"Description: {m.description or ''}"
            ).strip()
            docs.append(
                VectorDocument(
                    doc_id=f"material:{m.id}",
                    title=m.title,
                    content=content,
                    source_type="study_material",
                    source_id=str(m.id),
                    node_type="StudyMaterial",
                    url=m.file_path or "/student",
                    metadata={
                        "subject": m.subject,
                        "department": m.department,
                        "semester": m.semester,
                    },
                )
            )

        for n in Notice.query.all():
            date_str = n.created_at.strftime("%Y-%m-%d") if n.created_at else ""
            content = (
                f"Type: Notice. Title: {n.title}. Department: {n.department or 'All'}. "
                f"Date: {date_str}. Details: {n.content}"
            )
            docs.append(
                VectorDocument(
                    doc_id=f"notice:{n.id}",
                    title=n.title,
                    content=content,
                    source_type="notice",
                    source_id=str(n.id),
                    node_type="Notice",
                    url="/student",
                    metadata={
                        "department": n.department or "All",
                        "date": date_str,
                    },
                )
            )
    except Exception as exc:
        logger.debug("Skipping DB document indexing: %s", exc)
    return docs


# ── Embedding Providers ───────────────────────────────────────────────────────

class GeminiEmbeddingProvider:
    """Google Gemini text embeddings via the current `google-genai` SDK."""

    provider_name = "gemini"

    def __init__(
        self,
        api_key: str,
        model: str = "gemini-embedding-001",
        output_dimensionality: int = 768,
        batch_size: int = 50,
    ):
        from google import genai

        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.dim = int(output_dimensionality)
        self.batch_size = int(batch_size)

    def embed_documents(self, texts: Sequence[str]) -> List[np.ndarray]:
        """Embed document texts in safe batches using RETRIEVAL_DOCUMENT."""
        from google.genai import types

        vectors: List[np.ndarray] = []
        for start in range(0, len(texts), self.batch_size):
            batch = list(texts[start : start + self.batch_size])
            last_err: Optional[Exception] = None
            for attempt in range(3):
                try:
                    resp = self.client.models.embed_content(
                        model=self.model,
                        contents=batch,
                        config=types.EmbedContentConfig(
                            task_type="RETRIEVAL_DOCUMENT",
                            output_dimensionality=self.dim,
                        ),
                    )
                    for emb in resp.embeddings:
                        # Manual L2 normalization required for gemini-embedding-001 < 3072 dims
                        vectors.append(l2_normalize(emb.values))
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
                    time.sleep(0.8 * (attempt + 1))
            if last_err is not None:
                raise last_err
        return vectors

    def embed_query(self, text: str) -> np.ndarray:
        """Embed a single user query using RETRIEVAL_QUERY."""
        from google.genai import types

        resp = self.client.models.embed_content(
            model=self.model,
            contents=text,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=self.dim,
            ),
        )
        return l2_normalize(resp.embeddings[0].values)


class LocalTfidfEmbeddingProvider:
    """
    Offline TF-IDF dense-compatible vector fallback.
    Ensures semantic/vector retrieval and evaluation work even without an API key.
    """

    provider_name = "local_tfidf"
    model = "tfidf-bigram-v1"

    def __init__(self, max_features: int = 4096):
        self.max_features = max_features
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.dim: int = 0

    def fit(self, texts: Sequence[str]) -> None:
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True,
            max_features=self.max_features,
            stop_words="english",
        )
        mat = self.vectorizer.fit_transform(texts)
        self.dim = int(mat.shape[1])

    def embed_documents(self, texts: Sequence[str]) -> List[np.ndarray]:
        if self.vectorizer is None:
            self.fit(texts)
        mat = self.vectorizer.transform(texts).toarray().astype(np.float32)
        return [l2_normalize(row) for row in mat]

    def embed_query(self, text: str) -> np.ndarray:
        if self.vectorizer is None:
            raise RuntimeError("LocalTfidfEmbeddingProvider is not fitted yet.")
        vec = self.vectorizer.transform([text]).toarray()[0].astype(np.float32)
        return l2_normalize(vec)


# ── Lexical TF-IDF Retriever (for Hybrid RRF & Evaluation Baseline) ──────────

class LexicalTfidfRetriever:
    """In-memory TF-IDF lexical retriever used as baseline and RRF partner."""

    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True,
            stop_words="english",
        )
        self.documents: List[VectorDocument] = []
        self.matrix: Optional[np.ndarray] = None

    def fit(self, documents: Sequence[VectorDocument]) -> None:
        self.documents = list(documents)
        if not self.documents:
            self.matrix = None
            return
        corpus = [f"{d.title}. {d.content}" for d in self.documents]
        sparse = self.vectorizer.fit_transform(corpus)
        self.matrix = sparse

    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        if self.matrix is None or not self.documents or not query.strip():
            return []
        q_vec = self.vectorizer.transform([query])
        scores = (self.matrix @ q_vec.T).toarray().ravel()
        k = min(top_k, len(self.documents))
        top_indices = np.argpartition(scores, -k)[-k:]
        top_indices = top_indices[np.argsort(scores[top_indices])[::-1]]

        results: List[Dict[str, Any]] = []
        for idx in top_indices:
            score = float(scores[idx])
            if score <= 0.0:
                continue
            d = self.documents[idx]
            results.append(
                {
                    "doc_id": d.doc_id,
                    "source_type": d.source_type,
                    "source_id": d.source_id,
                    "node_type": d.node_type,
                    "title": d.title,
                    "content": d.content,
                    "url": d.url,
                    "metadata": d.metadata,
                    "score": round(score, 4),
                }
            )
        return results


# ── Main RAG Pipeline ─────────────────────────────────────────────────────────

class KGRAGPipeline:
    """
    Orchestrates vector indexing, hybrid semantic retrieval, LLM answer
    generation, and structured source citations.
    """

    def __init__(
        self,
        vector_db_path: str | Path,
        gemini_api_key: Optional[str] = None,
        embedding_model: str = "gemini-embedding-001",
        embedding_dim: int = 768,
        llm_model: str = "gemini-2.5-flash",
        prefer_gemini_embeddings: bool = True,
    ):
        self.store = SQLiteVectorStore(vector_db_path)
        self.gemini_api_key = (gemini_api_key or "").strip() or None
        self.embedding_model = embedding_model
        self.embedding_dim = int(embedding_dim)
        self.llm_model = llm_model
        self.prefer_gemini_embeddings = prefer_gemini_embeddings

        self.embedder: Any = None
        self.lexical = LexicalTfidfRetriever()
        self.documents: List[VectorDocument] = []
        self._genai_client = None

        if self.gemini_api_key:
            try:
                from google import genai
                self._genai_client = genai.Client(api_key=self.gemini_api_key)
            except Exception as exc:
                logger.warning("Could not initialize google-genai client: %s", exc)

    def _init_gemini_embedder(self) -> Optional[GeminiEmbeddingProvider]:
        if not (self.gemini_api_key and self.prefer_gemini_embeddings):
            return None
        try:
            return GeminiEmbeddingProvider(
                api_key=self.gemini_api_key,
                model=self.embedding_model,
                output_dimensionality=self.embedding_dim,
            )
        except Exception as exc:
            logger.warning("Gemini embedder init failed: %s", exc)
            return None

    def index_documents(
        self,
        documents: Sequence[VectorDocument],
        force_rebuild: bool = False,
        allow_fallback: bool = True,
    ) -> Dict[str, Any]:
        """
        Index documents into the persistent SQLite vector database.
        Performs idempotent incremental upserts using content hashes so repeated
        startups skip unchanged embeddings and save API quota.
        """
        self.documents = list(documents)
        self.lexical.fit(self.documents)

        if not self.documents:
            return {"indexed": 0, "skipped": 0, "total": 0, "provider": "none"}

        # Try Gemini embeddings first if enabled and configured
        provider_obj = self._init_gemini_embedder()
        if provider_obj is not None:
            try:
                existing = (
                    {}
                    if force_rebuild
                    else self.store.get_existing_hashes(
                        provider=provider_obj.provider_name,
                        model=provider_obj.model,
                        dim=provider_obj.dim,
                    )
                )
                to_embed = [
                    d for d in self.documents if existing.get(d.doc_id) != d.content_hash
                ]

                if force_rebuild:
                    self.store.clear_other_spaces(
                        provider_obj.provider_name,
                        provider_obj.model,
                        provider_obj.dim,
                    )

                if to_embed:
                    batch_size = max(1, provider_obj.batch_size)
                    for start in range(0, len(to_embed), batch_size):
                        batch_docs = to_embed[start : start + batch_size]
                        batch_texts = [f"{d.title}\n{d.content}" for d in batch_docs]
                        batch_vecs = provider_obj.embed_documents(batch_texts)
                        self.store.upsert_documents(
                            documents=batch_docs,
                            embeddings=batch_vecs,
                            provider=provider_obj.provider_name,
                            model=provider_obj.model,
                        )

                self.embedder = provider_obj
                return {
                    "provider": provider_obj.provider_name,
                    "model": provider_obj.model,
                    "dim": provider_obj.dim,
                    "indexed": len(to_embed),
                    "skipped": len(self.documents) - len(to_embed),
                    "total": len(self.documents),
                }
            except Exception as exc:
                logger.warning("Gemini embedding failed (%s). Falling back.", exc)
                if not allow_fallback:
                    raise

        # Offline TF-IDF vector fallback
        local_provider = LocalTfidfEmbeddingProvider(max_features=4096)
        texts = [f"{d.title}\n{d.content}" for d in self.documents]
        local_provider.fit(texts)
        vectors = local_provider.embed_documents(texts)

        # Clear any mismatched local_tfidf dimensions before upserting
        if force_rebuild:
            self.store.delete_by_source("knowledge_graph")
            self.store.delete_by_source("study_material")
            self.store.delete_by_source("notice")

        self.store.upsert_documents(
            documents=self.documents,
            embeddings=vectors,
            provider=local_provider.provider_name,
            model=local_provider.model,
        )
        self.embedder = local_provider
        return {
            "provider": local_provider.provider_name,
            "model": local_provider.model,
            "dim": local_provider.dim,
            "indexed": len(self.documents),
            "skipped": 0,
            "total": len(self.documents),
        }

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        min_score: float = 0.05,
        mode: str = "hybrid",
        source_type: Optional[str] = None,
        node_types: Optional[Sequence[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents.
        - mode="semantic": pure vector similarity search from SQLiteVectorStore
        - mode="lexical": pure TF-IDF lexical search
        - mode="hybrid": Reciprocal Rank Fusion of semantic + lexical
        """
        if not query or not query.strip():
            return []

        if mode == "lexical":
            return self.lexical.search(query, top_k=top_k)

        semantic_hits: List[Dict[str, Any]] = []
        if self.embedder is not None:
            try:
                q_vec = self.embedder.embed_query(query)
                semantic_hits = self.store.search(
                    query_vector=q_vec,
                    provider=self.embedder.provider_name,
                    model=self.embedder.model,
                    top_k=max(top_k * 2, 10) if mode == "hybrid" else top_k,
                    min_score=min_score,
                    source_type=source_type,
                    node_types=node_types,
                )
            except Exception as exc:
                logger.warning("Semantic search error: %s", exc)

        if mode == "semantic":
            return semantic_hits[:top_k]

        # Hybrid RRF
        lexical_hits = self.lexical.search(query, top_k=max(top_k * 2, 10))
        if source_type:
            lexical_hits = [h for h in lexical_hits if h["source_type"] == source_type]
        if node_types:
            allowed = set(node_types)
            lexical_hits = [h for h in lexical_hits if h["node_type"] in allowed]

        if not semantic_hits:
            return lexical_hits[:top_k]
        if not lexical_hits:
            return semantic_hits[:top_k]

        is_dense = getattr(self.embedder, "provider_name", "") == "gemini"
        weights = [0.7, 0.3] if is_dense else [0.55, 0.45]
        return reciprocal_rank_fusion(
            [semantic_hits, lexical_hits],
            k=60,
            top_k=top_k,
            weights=weights,
        )

    @staticmethod
    def format_citations(hits: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Convert retrieved vector hits into clean, numbered source citations."""
        citations: List[Dict[str, Any]] = []
        for idx, hit in enumerate(hits, start=1):
            raw_content = hit.get("content", "")
            snippet = raw_content[:180] + ("…" if len(raw_content) > 180 else "")
            citations.append(
                {
                    "index": idx,
                    "id": hit.get("doc_id", ""),
                    "title": hit.get("title", "Campus Source"),
                    "source_type": hit.get("source_type", "knowledge_graph"),
                    "node_type": hit.get("node_type", ""),
                    "score": round(float(hit.get("score", 0.0)), 4),
                    "rrf_score": hit.get("rrf_score"),
                    "snippet": snippet,
                    "url": hit.get("url") or "/",
                }
            )
        return citations

    def generate_answer(
        self,
        query: str,
        citations: Sequence[Dict[str, Any]],
        retrieved_docs: Sequence[Dict[str, Any]],
        kg_answer: Optional[str] = None,
        intent: str = "general_query",
    ) -> Tuple[str, str]:
        """
        Synthesize a grounded natural-language answer using Gemini LLM with inline
        citations `[1]`, `[2]`, etc. Falls back cleanly to `kg_answer` when the LLM
        is unavailable or for trivial conversational intents.

        Returns: (answer_text, answer_mode)
        """
        trivial_intents = {"greeting", "farewell", "thanks", "bot_identity"}
        if intent in trivial_intents:
            return kg_answer or "", "kg_deterministic"

        if not self._genai_client or not retrieved_docs:
            return kg_answer or "I couldn't find enough information to answer that.", "kg_deterministic"

        context_blocks: List[str] = []
        for idx, doc in enumerate(retrieved_docs, start=1):
            context_blocks.append(
                f"[{idx}] {doc.get('title', 'Source')} ({doc.get('node_type') or doc.get('source_type')})\n"
                f"{doc.get('content', '')}"
            )
        if kg_answer:
            context_blocks.append(f"[KG Structured Lookup]\n{kg_answer}")

        context_text = "\n\n".join(context_blocks)
        prompt = (
            "You are Ari, the helpful AI Campus Assistant for Sphoorthy Engineering College.\n"
            "Answer the user's question strictly using ONLY the retrieved campus sources below.\n"
            "Rules:\n"
            "1. Be concise, accurate, friendly, and format nicely with short bullet points or bold text where helpful.\n"
            "2. Cite supporting sources inline using bracketed numbers like [1], [2]. Only cite source numbers that appear below.\n"
            "3. Never invent facts, fees, names, dates, or statistics not present in the sources.\n"
            "4. If the retrieved sources contain links to study notes or notices, keep them intact.\n\n"
            f"Retrieved Sources:\n{context_text}\n\n"
            f"User Question: {query}\n"
            "Answer:"
        )

        try:
            resp = self._genai_client.models.generate_content(
                model=self.llm_model,
                contents=prompt,
            )
            text = (getattr(resp, "text", None) or "").strip()
            if text:
                return text, f"gemini_llm ({self.llm_model})"
        except Exception as exc:
            logger.warning("Gemini answer generation failed (%s); using KG fallback.", exc)

        return kg_answer or "I couldn't find enough information to answer that.", "kg_deterministic"

    def status(self) -> Dict[str, Any]:
        """Return runtime status of the RAG pipeline and vector DB."""
        store_stats = self.store.stats()
        return {
            "active_embedding_provider": getattr(self.embedder, "provider_name", None),
            "active_embedding_model": getattr(self.embedder, "model", None),
            "active_embedding_dim": getattr(self.embedder, "dim", 0),
            "llm_enabled": self._genai_client is not None,
            "llm_model": self.llm_model if self._genai_client is not None else None,
            "vector_store": store_stats,
        }
