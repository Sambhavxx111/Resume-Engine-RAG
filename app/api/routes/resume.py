from fastapi import APIRouter, Depends, File, UploadFile

from app.api.dependencies import get_resume_service
from app.core.security import validate_upload
from app.services.resume_service import ResumeService
from app.utils.file_handler import save_upload
from app.utils.helpers import stable_id

router = APIRouter()


@router.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...),
    service: ResumeService = Depends(get_resume_service),
) -> dict:
    await validate_upload(file)
    path = await save_upload(file)
    parsed = service.parse_resume_pdf(path)
    resume_id = stable_id(file.filename or "resume", parsed.get("raw_text", "")[:500])
    return {"resume_id": resume_id, "parsed_resume": parsed}

