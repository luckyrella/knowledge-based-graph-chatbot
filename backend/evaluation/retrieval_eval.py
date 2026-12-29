"""
Retrieval Evaluation Suite for KG-RAG
=====================================
Computes standard Information Retrieval (IR) metrics over a curated
ground-truth campus QA benchmark (`eval_dataset.json`):
- Precision@K (P@K)
- Recall@K    (R@K)
- Mean Reciprocal Rank (MRR)
- Hit Rate@K  (HR@K)

Compares three retrieval strategies side by side:
1. `lexical`  — TF-IDF cosine baseline
2. `semantic` — Dense Vector DB cosine similarity (Gemini / local fallback)
3. `hybrid`   — Reciprocal Rank Fusion (semantic + lexical)

Usage:
    py backend/evaluation/retrieval_eval.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

EVAL_DIR = Path(__file__).resolve().parent
BACKEND_DIR = EVAL_DIR.parent
PROJECT_ROOT = BACKEND_DIR.parent
DEFAULT_DATASET_PATH = EVAL_DIR / "eval_dataset.json"
DEFAULT_REPORT_PATH = EVAL_DIR / "evaluation_report.json"


# ── Core IR Metrics ───────────────────────────────────────────────────────────

def precision_at_k(retrieved_ids: Sequence[str], relevant_ids: Set[str], k: int) -> float:
    """Fraction of top-K retrieved documents that are relevant."""
    if k <= 0:
        return 0.0
    top_k = list(retrieved_ids[:k])
    hits = sum(1 for doc_id in top_k if doc_id in relevant_ids)
    return hits / float(k)


def recall_at_k(retrieved_ids: Sequence[str], relevant_ids: Set[str], k: int) -> float:
    """Fraction of all relevant documents recovered in the top-K."""
    if not relevant_ids or k <= 0:
        return 0.0
    top_k = list(retrieved_ids[:k])
    hits = sum(1 for doc_id in top_k if doc_id in relevant_ids)
    return hits / float(len(relevant_ids))


def reciprocal_rank(retrieved_ids: Sequence[str], relevant_ids: Set[str]) -> float:
    """1 / rank of the first relevant document (0.0 if none found)."""
    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1.0 / float(rank)
    return 0.0


def hit_rate_at_k(retrieved_ids: Sequence[str], relevant_ids: Set[str], k: int) -> float:
    """1.0 if at least one relevant document appears in top-K, else 0.0."""
    return 1.0 if any(doc_id in relevant_ids for doc_id in retrieved_ids[:k]) else 0.0


# ── Benchmark Runner ──────────────────────────────────────────────────────────

def load_eval_dataset(dataset_path: str | Path = DEFAULT_DATASET_PATH) -> List[Dict[str, Any]]:
    with open(dataset_path, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate_mode(
    rag_pipeline,
    dataset: Sequence[Dict[str, Any]],
    mode: str,
    k_values: Sequence[int] = (1, 3, 5),
) -> Dict[str, Any]:
    """Evaluate a single retrieval mode (`lexical`, `semantic`, or `hybrid`)."""
    max_k = max(k_values)
    per_query: List[Dict[str, Any]] = []

    sums_p: Dict[int, float] = {k: 0.0 for k in k_values}
    sums_r: Dict[int, float] = {k: 0.0 for k in k_values}
    sums_hr: Dict[int, float] = {k: 0.0 for k in k_values}
    sum_rr = 0.0

    for item in dataset:
        query = item["query"]
        relevant = set(item["relevant_ids"])
        hits = rag_pipeline.retrieve(query, top_k=max_k, min_score=0.0, mode=mode)
        retrieved_ids = [h["doc_id"] for h in hits]

        rr = reciprocal_rank(retrieved_ids, relevant)
        sum_rr += rr

        metrics_row: Dict[str, Any] = {
            "id": item.get("id", ""),
            "category": item.get("category", ""),
            "query": query,
            "relevant_ids": sorted(relevant),
            "retrieved_ids": retrieved_ids,
            "reciprocal_rank": round(rr, 4),
        }
        for k in k_values:
            pk = precision_at_k(retrieved_ids, relevant, k)
            rk = recall_at_k(retrieved_ids, relevant, k)
            hrk = hit_rate_at_k(retrieved_ids, relevant, k)
            sums_p[k] += pk
            sums_r[k] += rk
            sums_hr[k] += hrk
            metrics_row[f"precision@{k}"] = round(pk, 4)
            metrics_row[f"recall@{k}"] = round(rk, 4)
            metrics_row[f"hit_rate@{k}"] = round(hrk, 4)

        per_query.append(metrics_row)

    n = float(len(dataset)) or 1.0
    summary: Dict[str, Any] = {
        "mode": mode,
        "num_queries": len(dataset),
        "mrr": round(sum_rr / n, 4),
    }
    for k in k_values:
        summary[f"precision@{k}"] = round(sums_p[k] / n, 4)
        summary[f"recall@{k}"] = round(sums_r[k] / n, 4)
        summary[f"hit_rate@{k}"] = round(sums_hr[k] / n, 4)

    return {"summary": summary, "per_query": per_query}


def run_evaluation(
    rag_pipeline,
    dataset_path: str | Path = DEFAULT_DATASET_PATH,
    k_values: Sequence[int] = (1, 3, 5),
    modes: Sequence[str] = ("lexical", "semantic", "hybrid"),
    save_report_path: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Run full benchmark across all requested retrieval modes."""
    dataset = load_eval_dataset(dataset_path)
    results_by_mode: Dict[str, Any] = {}
    comparison_table: List[Dict[str, Any]] = []

    for mode in modes:
        mode_res = evaluate_mode(rag_pipeline, dataset, mode=mode, k_values=k_values)
        results_by_mode[mode] = mode_res
        comparison_table.append(mode_res["summary"])

    report = {
        "embedding_provider": getattr(rag_pipeline.embedder, "provider_name", None),
        "embedding_model": getattr(rag_pipeline.embedder, "model", None),
        "embedding_dim": getattr(rag_pipeline.embedder, "dim", 0),
        "dataset_size": len(dataset),
        "k_values": list(k_values),
        "comparison": comparison_table,
        "details": results_by_mode,
    }

    if save_report_path:
        out_path = Path(save_report_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

    return report


def format_markdown_summary(report: Dict[str, Any]) -> str:
    """Format the comparison table as clean Markdown for project reports."""
    lines = [
        "### Retrieval Evaluation Summary",
        f"- **Embedding Provider:** `{report.get('embedding_provider')}` "
        f"(`{report.get('embedding_model')}`, dim={report.get('embedding_dim')})",
        f"- **Benchmark Queries:** {report.get('dataset_size')}",
        "",
        "| Mode | P@1 | R@1 | P@3 | R@3 | P@5 | R@5 | Hit@5 | MRR |",
        "|------|-----|-----|-----|-----|-----|-----|-------|-----|",
    ]
    for row in report.get("comparison", []):
        lines.append(
            f"| `{row['mode']}` | "
            f"{row.get('precision@1', 0):.4f} | {row.get('recall@1', 0):.4f} | "
            f"{row.get('precision@3', 0):.4f} | {row.get('recall@3', 0):.4f} | "
            f"{row.get('precision@5', 0):.4f} | {row.get('recall@5', 0):.4f} | "
            f"{row.get('hit_rate@5', 0):.4f} | **{row.get('mrr', 0):.4f}** |"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv

    sys.path.insert(0, str(PROJECT_ROOT))
    sys.path.insert(0, str(BACKEND_DIR))
    load_dotenv(PROJECT_ROOT / ".env")

    from knowledge_graph.kg_builder import KnowledgeGraphBuilder
    from knowledge_graph.rag_pipeline import KGRAGPipeline, build_documents_from_graph

    data_path = BACKEND_DIR / "data" / "college_data.json"
    kg_builder = KnowledgeGraphBuilder(str(data_path))
    graph = kg_builder.build_graph()
    docs = build_documents_from_graph(graph)

    vector_db_path = PROJECT_ROOT / "instance" / "vector_store.db"
    rag = KGRAGPipeline(
        vector_db_path=vector_db_path,
        gemini_api_key=os.environ.get("GEMINI_API_KEY"),
        embedding_model=os.environ.get("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001"),
        embedding_dim=int(os.environ.get("GEMINI_EMBEDDING_DIM", "768")),
        llm_model=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
    )

    print(f"Indexing {len(docs)} Knowledge Graph documents into {vector_db_path} ...")
    idx_info = rag.index_documents(docs, force_rebuild=False)
    print(f"Index summary: {idx_info}\n")

    eval_report = run_evaluation(
        rag,
        dataset_path=DEFAULT_DATASET_PATH,
        k_values=(1, 3, 5),
        modes=("lexical", "semantic", "hybrid"),
        save_report_path=DEFAULT_REPORT_PATH,
    )
    print(format_markdown_summary(eval_report))
    print(f"\nFull report saved to: {DEFAULT_REPORT_PATH}")
