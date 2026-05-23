from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import AnalysisRecord, JobDescriptionRecord, ResumeRecord
from app.database.schemas import AnalysisCreate, JobDescriptionCreate, ResumeCreate


async def create_resume(session: AsyncSession, payload: ResumeCreate) -> ResumeRecord:
    record = ResumeRecord(**payload.model_dump())
    session.add(record)
    await session.commit()
    await session.refresh(record)
    return record


async def create_job_description(session: AsyncSession, payload: JobDescriptionCreate) -> JobDescriptionRecord:
    record = JobDescriptionRecord(**payload.model_dump())
    session.add(record)
    await session.commit()
    await session.refresh(record)
    return record


async def create_analysis(session: AsyncSession, payload: AnalysisCreate) -> AnalysisRecord:
    record = AnalysisRecord(**payload.model_dump())
    session.add(record)
    await session.commit()
    await session.refresh(record)
    return record

