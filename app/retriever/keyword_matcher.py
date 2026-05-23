from app.core.config import get_settings
from app.utils.tokenizer import word_tokens


def keyword_overlap(query: str, document: str) -> float:
    query_terms = set(word_tokens(query))
    doc_terms = set(word_tokens(document))
    if not query_terms:
        return 0.0
    return len(query_terms & doc_terms) / len(query_terms)


def bm25_rank(query: str, documents: list[dict], limit: int = 8) -> list[dict]:
    if not documents:
        return []
    if not get_settings().enable_bm25:
        ranked = [{**doc, "keyword_score": keyword_overlap(query, doc.get("text", ""))} for doc in documents]
        return sorted(ranked, key=lambda item: item["keyword_score"], reverse=True)[:limit]

    from rank_bm25 import BM25Okapi

    tokenized = [word_tokens(doc["text"]) for doc in documents]
    bm25 = BM25Okapi(tokenized)
    scores = bm25.get_scores(word_tokens(query))
    min_score = min(scores) if len(scores) else 0.0
    shifted = [float(score - min_score) for score in scores]
    max_score = max(shifted) if shifted and max(shifted) > 0 else 1.0
    ranked = []
    for doc, score in zip(documents, shifted):
        ranked.append({**doc, "keyword_score": float(score / max_score)})
    return sorted(ranked, key=lambda item: item["keyword_score"], reverse=True)[:limit]
