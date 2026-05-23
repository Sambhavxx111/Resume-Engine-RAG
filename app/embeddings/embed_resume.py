from app.embeddings.chunker import TextChunk, chunk_sections
from app.embeddings.embedding_model import get_embedding_model


def embed_resume(parsed_resume: dict, resume_id: str) -> list[dict]:
    chunks = chunk_sections(parsed_resume.get("sections", {}), resume_id)
    vectors = get_embedding_model().embed([chunk.text for chunk in chunks])
    return [_record(chunk, vector, "resume") for chunk, vector in zip(chunks, vectors)]


def _record(chunk: TextChunk, vector: list[float], document_type: str) -> dict:
    return {"text": chunk.text, "vector": vector, "metadata": {**chunk.metadata, "document_type": document_type}}

