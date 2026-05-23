from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "ATS Optimizer RAG Engine"
    app_version: str = "1.0.0"
    api_prefix: str = "/api/v1"
    environment: str = "local"
    log_level: str = "INFO"
    cors_origins: list[str] = Field(default_factory=lambda: ["*"])

    upload_dir: Path = Path("data/uploads")
    max_upload_mb: int = 10

    embedding_model_name: str = "BAAI/bge-small-en-v1.5"
    embedding_batch_size: int = 16
    enable_semantic_embeddings: bool = False
    enable_bm25: bool = False

    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: str | None = None
    qdrant_collection: str = "ats_resume_chunks"
    qdrant_timeout: float = 10.0

    postgres_dsn: str = "postgresql+asyncpg://ats:ats@localhost:5432/ats_optimizer"

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "phi3"
    ollama_timeout: float = 90.0

    semantic_weight: float = 0.6
    keyword_weight: float = 0.4


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    return settings
