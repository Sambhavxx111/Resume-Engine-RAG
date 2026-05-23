import logging

from app.embeddings.chunker import chunk_sections
from app.embeddings.embed_resume import embed_resume
from app.retriever.retrieval_pipeline import retrieve_relevant_sections
from app.utils.helpers import stable_id
from app.vector_db.upsert import upsert_vectors

logger = logging.getLogger(__name__)


class RetrievalService:
    def build_resume_corpus(self, parsed_resume: dict, resume_id: str | None = None) -> list[dict]:
        source_id = resume_id or stable_id(parsed_resume.get("raw_text", "")[:500])
        chunks = chunk_sections(parsed_resume.get("sections", {}), source_id)
        return [{"text": chunk.text, "metadata": chunk.metadata} for chunk in chunks]

    def retrieve(self, parsed_resume: dict, parsed_jd: dict, limit: int = 8) -> list[dict]:
        corpus = self.build_resume_corpus(parsed_resume)
        query = parsed_jd.get("requirements") or parsed_jd.get("raw_text", "")
        return retrieve_relevant_sections(query, corpus, limit=limit)

    def index_resume_best_effort(self, parsed_resume: dict, resume_id: str | None = None) -> int:
        try:
            records = embed_resume(parsed_resume, resume_id or stable_id(parsed_resume.get("raw_text", "")[:500]))
            return upsert_vectors(records)
        except Exception as exc:
            logger.warning("Skipping Qdrant indexing because vector service is unavailable: %s", exc)
            return 0

