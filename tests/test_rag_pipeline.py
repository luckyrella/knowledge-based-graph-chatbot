"""
Tests for Vector DB Store, RAG Pipeline, IR Metrics & Flask RAG Endpoints
"""
import sys
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = PROJECT_ROOT / "backend"
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(BACKEND_DIR))

import numpy as np

from evaluation.retrieval_eval import (
    hit_rate_at_k,
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
)
from knowledge_graph.kg_builder import KnowledgeGraphBuilder
from knowledge_graph.rag_pipeline import KGRAGPipeline, build_documents_from_graph
from knowledge_graph.vector_store import SQLiteVectorStore, VectorDocument, reciprocal_rank_fusion


def test_ir_metrics_exact_values():
    retrieved = ["d1", "d2", "d3", "d4", "d5"]
    relevant = {"d2", "d4"}

    assert precision_at_k(retrieved, relevant, 1) == 0.0
    assert precision_at_k(retrieved, relevant, 2) == 0.5
    assert precision_at_k(retrieved, relevant, 4) == 0.5
    assert recall_at_k(retrieved, relevant, 1) == 0.0
    assert recall_at_k(retrieved, relevant, 2) == 0.5
    assert recall_at_k(retrieved, relevant, 4) == 1.0
    assert reciprocal_rank(retrieved, relevant) == 0.5
    assert hit_rate_at_k(retrieved, relevant, 1) == 0.0
    assert hit_rate_at_k(retrieved, relevant, 2) == 1.0


def test_vector_store_crud_and_filtering():
    with tempfile.TemporaryDirectory() as tmp:
        store = SQLiteVectorStore(Path(tmp) / "test_vec.db")
        docs = [
            VectorDocument("doc:1", "CSE Department", "Computer science branch", node_type="Department"),
            VectorDocument("doc:2", "B.Tech Fees", "Tuition fee structure", node_type="Fee"),
        ]
        vecs = [np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])]
        upserted = store.upsert_documents(docs, vecs, provider="test", model="m1")
        assert upserted == 2

        hits = store.search([0.9, 0.1, 0.0], provider="test", model="m1", top_k=2)
        assert hits[0]["doc_id"] == "doc:1"
        assert hits[0]["score"] > hits[1]["score"]

        filtered = store.search(
            [0.9, 0.1, 0.0], provider="test", model="m1", top_k=2, node_types=["Fee"]
        )
        assert len(filtered) == 1
        assert filtered[0]["doc_id"] == "doc:2"

        # Different model space must never mix
        assert store.search([1.0, 0.0, 0.0], provider="other", model="m2", top_k=2) == []

        stats = store.stats()
        assert stats["total_documents"] == 2
        assert stats["by_node_type"]["Department"] == 1


def test_rrf_fusion():
    list_a = [{"doc_id": "a", "score": 0.9}, {"doc_id": "b", "score": 0.8}]
    list_b = [{"doc_id": "b", "score": 0.95}, {"doc_id": "c", "score": 0.7}]
    fused = reciprocal_rank_fusion([list_a, list_b], top_k=3)
    assert fused[0]["doc_id"] == "b"
    assert len(fused) == 3


def test_rag_pipeline_offline_indexing_and_citations():
    with tempfile.TemporaryDirectory() as tmp:
        kg = KnowledgeGraphBuilder(str(BACKEND_DIR / "data" / "college_data.json")).build_graph()
        docs = build_documents_from_graph(kg)
        assert len(docs) > 100

        pipeline = KGRAGPipeline(
            vector_db_path=Path(tmp) / "vec.db",
            gemini_api_key=None,
            prefer_gemini_embeddings=False,
        )
        summary = pipeline.index_documents(docs)
        assert summary["provider"] == "local_tfidf"
        assert summary["total"] == len(docs)

        hits = pipeline.retrieve("highest placement package", top_k=5, mode="hybrid")
        assert len(hits) > 0
        citations = pipeline.format_citations(hits)
        assert citations[0]["index"] == 1
        assert "title" in citations[0] and "url" in citations[0]

        ans, mode = pipeline.generate_answer(
            "What is the highest package?", citations, hits, kg_answer="12 LPA", intent="placement_info"
        )
        assert ans == "12 LPA"
        assert mode == "kg_deterministic"


def test_flask_rag_endpoints_and_chat_contract():
    import app as root_app

    client = root_app.app.test_client()

    # /api/rag/status
    res = client.get("/api/rag/status")
    assert res.status_code == 200
    status = res.get_json()
    assert status["vector_store"]["total_documents"] > 0

    # /api/rag/search
    res = client.post("/api/rag/search", json={"query": "placements highest package", "top_k": 3})
    assert res.status_code == 200
    data = res.get_json()
    assert len(data["results"]) >= 1
    assert data["results"][0]["index"] == 1

    # /api/chat keeps legacy fields + adds citations/modes
    res = client.post("/api/chat", json={"message": "Tell me about placements"})
    assert res.status_code == 200
    chat = res.get_json()
    for key in ("response", "intent", "entities", "graph_trace", "citations", "retrieval_mode", "answer_mode"):
        assert key in chat
    assert isinstance(chat["citations"], list)
    assert len(chat["citations"]) >= 1
