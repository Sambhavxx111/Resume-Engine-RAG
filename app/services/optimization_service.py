from typing import Any

from app.llm.resume_optimizer import optimize_resume_payload
from app.services.ats_service import ATSService
from app.services.retrieval_service import RetrievalService


class OptimizationService:
    def __init__(self, ats_service: ATSService | None = None, retrieval_service: RetrievalService | None = None) -> None:
        self.retrieval_service = retrieval_service or RetrievalService()
        self.ats_service = ats_service or ATSService(self.retrieval_service)

    async def optimize(self, parsed_resume: dict[str, Any], parsed_jd: dict[str, Any], role: str | None = None) -> dict[str, Any]:
        analysis = self.ats_service.analyze(parsed_resume, parsed_jd, role)
        retrieved = self.retrieval_service.retrieve(parsed_resume, parsed_jd)
        optimizations = await optimize_resume_payload(parsed_resume, parsed_jd, analysis, retrieved)
        return {
            **analysis,
            **optimizations,
            "formatting_warnings": analysis.get("formatting_warnings", []),
        }

