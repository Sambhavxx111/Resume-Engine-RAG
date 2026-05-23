from qdrant_client.http import models

from app.core.config import get_settings
from app.core.constants import RESUME_COLLECTION_VECTOR_SIZE
from app.vector_db.qdrant_client import get_qdrant_client


def ensure_collection(collection_name: str | None = None, vector_size: int = RESUME_COLLECTION_VECTOR_SIZE) -> str:
    settings = get_settings()
    name = collection_name or settings.qdrant_collection
    client = get_qdrant_client()
    existing = {collection.name for collection in client.get_collections().collections}
    if name not in existing:
        client.create_collection(
            collection_name=name,
            vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE),
        )
    return name

