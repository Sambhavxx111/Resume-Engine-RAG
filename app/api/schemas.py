from typing import Any

from pydantic import BaseModel, Field


class JobDescriptionPayload(BaseModel):
    job_description: str = Field(min_length=20, max_length=100_000)
    title: str | None = None


class AnalyzePayload(BaseModel):
    resume_text: str | None = Field(default=None, max_length=100_000)
    parsed_resume: dict[str, Any] | None = None
    job_description: str = Field(min_length=20, max_length=100_000)
    role: str | None = None
    index_resume: bool = False


class OptimizePayload(AnalyzePayload):
    model_config = {"json_schema_extra": {"description": "Optimization request using either parsed resume JSON or raw resume text."}}


class UploadResponse(BaseModel):
    resume_id: str
    parsed_resume: dict[str, Any]


class JDResponse(BaseModel):
    jd_id: str
    parsed_job_description: dict[str, Any]
