from app.embeddings.embedding_model import get_embedding_model
from app.retriever.keyword_matcher import bm25_rank


def semantic_rank(query: str, documents: list[dict], limit: int = 8) -> list[dict]:
    import numpy as np
    from sklearn.metrics.pairwise import cosine_similarity

    if not documents:
        return []
    try:
        model = get_embedding_model()
        vectors = model.embed([doc["text"] for doc in documents])
        query_vector = model.embed_one(query)
        scores = cosine_similarity(np.asarray([query_vector]), np.asarray(vectors))[0]
        ranked = [{**doc, "semantic_score": float(score)} for doc, score in zip(documents, scores)]
        return sorted(ranked, key=lambda item: item["semantic_score"], reverse=True)[:limit]
    except Exception:
        return [
            {**doc, "semantic_score": float(doc.get("keyword_score", 0.0))}
            for doc in bm25_rank(query, documents, limit=limit)
        ]
