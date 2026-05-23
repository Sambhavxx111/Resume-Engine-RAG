from app.retriever.keyword_matcher import keyword_overlap
from app.retriever.reranker import hybrid_rank


def test_keyword_overlap_scores_shared_terms():
    assert keyword_overlap("python fastapi docker", "Built Python APIs with FastAPI") > 0.3


def test_hybrid_rank_orders_by_final_score():
    docs = [
        {"text": "Python FastAPI PostgreSQL", "semantic_score": 0.8},
        {"text": "Graphic design portfolio", "semantic_score": 0.2},
    ]
    ranked = hybrid_rank("Python FastAPI", docs)
    assert ranked[0]["text"].startswith("Python")

