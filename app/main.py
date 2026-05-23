from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import analyze, health, jd, optimize, resume
from app.core.config import get_settings
from app.core.logger import configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    api = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Internal ATS optimization engine for Resume Engine platforms.",
    )
    api.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    api.include_router(health.router, prefix=settings.api_prefix, tags=["health"])
    api.include_router(resume.router, prefix=settings.api_prefix, tags=["resume"])
    api.include_router(jd.router, prefix=settings.api_prefix, tags=["job-description"])
    api.include_router(analyze.router, prefix=settings.api_prefix, tags=["analysis"])
    api.include_router(optimize.router, prefix=settings.api_prefix, tags=["optimization"])
    return api


app = create_app()

