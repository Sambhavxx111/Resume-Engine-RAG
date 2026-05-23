from app.embeddings.embedding_model import get_embedding_model
from app.retriever.reranker import hybrid_rank
from app.vector_db.search import search_vectors


def hybrid_vector_search(query: str, corpus: list[dict], limit: int = 8) -> list[dict]:
    vector = get_embedding_model().embed_one(query)
    semantic = search_vectors(vector, limit=limit)
    semantic_docs = [{"text": r["payload"].get("text", ""), "semantic_score": r["score"], "metadata": r["payload"]} for r in semantic]
    return hybrid_rank(query, semantic_docs or corpus, limit=limit)

