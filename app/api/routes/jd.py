from fastapi import APIRouter, Depends

from app.api.dependencies import get_resume_service
from app.api.schemas import JobDescriptionPayload
from app.services.resume_service import ResumeService
from app.utils.helpers import stable_id

router = APIRouter()


@router.post("/upload-jd")
async def upload_jd(payload: JobDescriptionPayload, service: ResumeService = Depends(get_resume_service)) -> dict:
    parsed = service.parse_job_description_text(payload.job_description)
    if payload.title and not parsed.get("title"):
        parsed["title"] = payload.title
    return {"jd_id": stable_id(parsed.get("raw_text", "")[:500]), "parsed_job_description": parsed}

