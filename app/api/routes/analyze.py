from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_ats_service, get_resume_service, get_retrieval_service
from app.api.schemas import AnalyzePayload
from app.parser.section_splitter import extract_bullets, split_sections
from app.services.ats_service import ATSService
from app.services.resume_service import ResumeService
from app.services.retrieval_service import RetrievalService
from app.skills.skill_extractor import extract_skills
from app.utils.helpers import stable_id
from app.utils.text_cleaner import clean_text

router = APIRouter()


@router.post("/analyze")
async def analyze(
    payload: AnalyzePayload,
    resume_service: ResumeService = Depends(get_resume_service),
    ats_service: ATSService = Depends(get_ats_service),
    retrieval_service: RetrievalService = Depends(get_retrieval_service),
) -> dict:
    parsed_resume = payload.parsed_resume or _parse_resume_text(payload.resume_text)
    if not parsed_resume:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Provide parsed_resume or resume_text.")
    parsed_jd = resume_service.parse_job_description_text(payload.job_description)
    if payload.index_resume:
        retrieval_service.index_resume_best_effort(parsed_resume, stable_id(parsed_resume.get("raw_text", "")[:500]))
    return ats_service.analyze(parsed_resume, parsed_jd, payload.role)


def _parse_resume_text(text: str | None) -> dict:
    if not text:
        return {}
    cleaned = clean_text(text)
    sections = split_sections(cleaned)
    return {
        "raw_text": cleaned,
        "sections": sections,
        "skills": extract_skills(cleaned),
        "bullets": extract_bullets(sections.get("experience", cleaned)),
        "years_of_experience": 0.0,
        "formatting_warnings": [],
    }

