from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import get_settings


async def save_upload(file: UploadFile, prefix: str = "resume") -> Path:
    settings = get_settings()
    suffix = Path(file.filename or "upload.pdf").suffix.lower()
    target = settings.upload_dir / f"{prefix}_{uuid4().hex}{suffix}"
    with target.open("wb") as handle:
        while chunk := await file.read(1024 * 1024):
            handle.write(chunk)
    await file.seek(0)
    return target

