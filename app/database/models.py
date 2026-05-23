from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    __abstract__ = True


def _id() -> str:
    return uuid4().hex


class ResumeRecord(Base):
    __tablename__ = "ats_resumes"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=_id)
    filename: Mapped[str] = mapped_column(String(255))
    raw_text: Mapped[str] = mapped_column(Text)
    parsed_data: Mapped[dict] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class JobDescriptionRecord(Base):
    __tablename__ = "ats_job_descriptions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=_id)
    title: Mapped[str | None] = mapped_column(String(255), nullable=True)
    raw_text: Mapped[str] = mapped_column(Text)
    parsed_data: Mapped[dict] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class AnalysisRecord(Base):
    __tablename__ = "ats_analysis_history"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=_id)
    resume_id: Mapped[str | None] = mapped_column(ForeignKey("ats_resumes.id"), nullable=True)
    jd_id: Mapped[str | None] = mapped_column(ForeignKey("ats_job_descriptions.id"), nullable=True)
    ats_score: Mapped[int] = mapped_column(Integer)
    result: Mapped[dict] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    resume: Mapped[ResumeRecord | None] = relationship()
    job_description: Mapped[JobDescriptionRecord | None] = relationship()
