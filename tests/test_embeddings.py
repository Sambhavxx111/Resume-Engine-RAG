from app.embeddings.chunker import chunk_sections


def test_chunk_sections_keeps_metadata():
    chunks = chunk_sections({"experience": "- Built APIs with Python and FastAPI for internal users."}, "resume-1", min_chars=1)
    assert chunks
    assert chunks[0].metadata["source_id"] == "resume-1"
    assert chunks[0].metadata["section"] == "experience"

