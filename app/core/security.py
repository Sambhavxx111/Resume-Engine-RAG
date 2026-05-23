from pathlib import Path

from fastapi import HTTPException, UploadFile, status

from app.core.config import get_settings


ALLOWED_RESUME_EXTENSIONS = {".pdf"}


async def validate_upload(file: UploadFile) -> None:
    settings = get_settings()
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_RESUME_EXTENSIONS:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only PDF resumes are supported.")

    content_length = file.headers.get("content-length")
    if content_length and int(content_length) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Resume file is too large.")

