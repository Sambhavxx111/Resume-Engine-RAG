from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ResumeCreate(BaseModel):
    filename: str
    raw_text: str
    parsed_data: dict[str, Any]


class JobDescriptionCreate(BaseModel):
    title: str | None = None
    raw_text: str
    parsed_data: dict[str, Any]


class AnalysisCreate(BaseModel):
    resume_id: str | None = None
    jd_id: str | None = None
    ats_score: int
    result: dict[str, Any]


class StoredRecord(BaseModel):
    id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

