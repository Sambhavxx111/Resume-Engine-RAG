from typing import Any

from app.scorer.ats_score import compute_ats_score
from app.services.retrieval_service import RetrievalService


class ATSService:
    def __init__(self, retrieval_service: RetrievalService | None = None) -> None:
        self.retrieval_service = retrieval_service or RetrievalService()

    def analyze(self, parsed_resume: dict[str, Any], parsed_jd: dict[str, Any], role: str | None = None) -> dict[str, Any]:
        retrieved = self.retrieval_service.retrieve(parsed_resume, parsed_jd)
        score = compute_ats_score(parsed_resume, parsed_jd, role)
        ranked_sections = [
            {
                "section": item.get("metadata", {}).get("section"),
                "text": item.get("text"),
                "semantic_score": round(float(item.get("semantic_score", 0.0)) * 100, 2),
                "keyword_score": round(float(item.get("keyword_score", 0.0)) * 100, 2),
                "final_score": round(float(item.get("final_score", 0.0)) * 100, 2),
            }
            for item in retrieved
        ]
        return {
            **score,
            "retrieved_sections": ranked_sections,
            "resume_section_ranking": ranked_sections,
        }

