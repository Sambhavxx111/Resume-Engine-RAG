from app.retriever.keyword_matcher import bm25_rank
from app.retriever.reranker import hybrid_rank
from app.retriever.semantic_retriever import semantic_rank


def retrieve_relevant_sections(query: str, documents: list[dict], limit: int = 8) -> list[dict]:
    semantic = semantic_rank(query, documents, limit=max(limit, len(documents)))
    by_text = {doc["text"]: doc for doc in semantic}
    for doc in bm25_rank(query, documents, limit=max(limit, len(documents))):
        by_text.setdefault(doc["text"], doc).update({"keyword_score": doc.get("keyword_score", 0.0)})
    return hybrid_rank(query, list(by_text.values()), limit=limit)

