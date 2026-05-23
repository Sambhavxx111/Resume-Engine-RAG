from app.core.config import get_settings
from app.vector_db.collections import ensure_collection
from app.vector_db.qdrant_client import get_qdrant_client


def search_vectors(vector: list[float], limit: int = 8, collection_name: str | None = None, filters: dict | None = None) -> list[dict]:
    name = ensure_collection(collection_name, len(vector))
    query_filter = None
    if filters:
        from qdrant_client.http import models

        query_filter = models.Filter(
            must=[models.FieldCondition(key=key, match=models.MatchValue(value=value)) for key, value in filters.items()]
        )
    results = get_qdrant_client().search(
        collection_name=name or get_settings().qdrant_collection,
        query_vector=vector,
        query_filter=query_filter,
        limit=limit,
        with_payload=True,
    )
    return [{"id": str(item.id), "score": float(item.score), "payload": item.payload or {}} for item in results]

