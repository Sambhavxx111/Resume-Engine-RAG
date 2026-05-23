from app.core.config import get_settings
from app.retriever.keyword_matcher import keyword_overlap


def hybrid_rank(query: str, documents: list[dict], limit: int = 8) -> list[dict]:
    settings = get_settings()
    ranked: list[dict] = []
    for doc in documents:
        semantic = float(doc.get("semantic_score", 0.0))
        keyword = float(doc.get("keyword_score", keyword_overlap(query, doc.get("text", ""))))
        final = settings.semantic_weight * semantic + settings.keyword_weight * keyword
        ranked.append({**doc, "keyword_score": keyword, "final_score": final})
    return sorted(ranked, key=lambda item: item["final_score"], reverse=True)[:limit]

