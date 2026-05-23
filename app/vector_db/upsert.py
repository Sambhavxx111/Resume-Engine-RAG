from uuid import UUID

from qdrant_client.http import models

from app.core.config import get_settings
from app.utils.helpers import stable_id
from app.vector_db.collections import ensure_collection
from app.vector_db.qdrant_client import get_qdrant_client


def upsert_vectors(records: list[dict], collection_name: str | None = None) -> int:
    if not records:
        return 0
    name = ensure_collection(collection_name, len(records[0]["vector"]))
    points = [
        models.PointStruct(
            id=str(UUID(stable_id(record["metadata"].get("source_id", ""), record["metadata"].get("section", ""), str(record["metadata"].get("chunk_index", 0)))[:32])),
            vector=record["vector"],
            payload={"text": record["text"], **record["metadata"]},
        )
        for record in records
    ]
    get_qdrant_client().upsert(collection_name=name or get_settings().qdrant_collection, points=points)
    return len(points)
