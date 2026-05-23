from app.services.ats_service import ATSService
from app.services.optimization_service import OptimizationService
from app.services.resume_service import ResumeService
from app.services.retrieval_service import RetrievalService


def get_resume_service() -> ResumeService:
    return ResumeService()


def get_retrieval_service() -> RetrievalService:
    return RetrievalService()


def get_ats_service() -> ATSService:
    return ATSService(get_retrieval_service())


def get_optimization_service() -> OptimizationService:
    retrieval = get_retrieval_service()
    return OptimizationService(ATSService(retrieval), retrieval)

