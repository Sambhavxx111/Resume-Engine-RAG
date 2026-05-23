from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_optimization_service, get_resume_service
from app.api.routes.analyze import _parse_resume_text
from app.api.schemas import OptimizePayload
from app.services.optimization_service import OptimizationService
from app.services.resume_service import ResumeService

router = APIRouter()


@router.post("/optimize")
async def optimize(
    payload: OptimizePayload,
    resume_service: ResumeService = Depends(get_resume_service),
    optimization_service: OptimizationService = Depends(get_optimization_service),
) -> dict:
    parsed_resume = payload.parsed_resume or _parse_resume_text(payload.resume_text)
    if not parsed_resume:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Provide parsed_resume or resume_text.")
    parsed_jd = resume_service.parse_job_description_text(payload.job_description)
    return await optimization_service.optimize(parsed_resume, parsed_jd, payload.role)

