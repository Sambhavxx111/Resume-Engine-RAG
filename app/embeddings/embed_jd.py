from app.embeddings.chunker import TextChunk
from app.embeddings.embedding_model import get_embedding_model
from app.utils.helpers import stable_id


def embed_job_description(parsed_jd: dict, jd_id: str | None = None) -> list[dict]:
    doc_id = jd_id or stable_id(parsed_jd.get("raw_text", "")[:500])
    parts = [
        ("requirements", parsed_jd.get("requirements") or parsed_jd.get("raw_text", "")),
        ("responsibilities", parsed_jd.get("responsibilities", "")),
        ("keywords", " ".join(parsed_jd.get("keywords", []))),
    ]
    chunks = [TextChunk(text=text, metadata={"source_id": doc_id, "section": section, "chunk_index": i}) for i, (section, text) in enumerate(parts) if text]
    vectors = get_embedding_model().embed([chunk.text for chunk in chunks])
    return [{"text": chunk.text, "vector": vector, "metadata": {**chunk.metadata, "document_type": "job_description"}} for chunk, vector in zip(chunks, vectors)]

