# ATS Resume Optimizer RAG Engine

Internal AI subsystem for a larger Resume Engine platform. It exposes API-first services for resume parsing, job description parsing, hybrid retrieval, ATS scoring, and Ollama-backed resume optimization. It does not include frontend UI, authentication, billing, user accounts, or standalone SaaS features.

## Architecture

```text
Resume Engine Platform
  -> FastAPI ATS Optimization Service
  -> Parser + Skills + Embeddings
  -> Qdrant Retrieval + BM25
  -> ATS Scoring
  -> Ollama Local LLM Optimization
  -> Structured JSON Response
```

The service is designed to be moved into a larger monorepo under `services/ats_optimizer/`.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
copy .env.example .env
```

Install Ollama and pull a local model:

```bash
ollama pull phi3
# or
ollama pull qwen2.5:3b
```

Start infrastructure:

```bash
docker compose up -d postgres qdrant
```

Run the API:

```bash
uvicorn app.main:app --reload --port 8000
```

Health check:

```bash
curl http://localhost:8000/api/v1/health
```

## Docker

```bash
docker compose up --build
```

The API runs at `http://localhost:8000`. Qdrant runs at `http://localhost:6333`. PostgreSQL runs on port `5432`.

## API Examples

Upload a PDF resume:

```bash
curl -X POST http://localhost:8000/api/v1/upload-resume \
  -F "file=@resume.pdf"
```

Parse a job description:

```bash
curl -X POST http://localhost:8000/api/v1/upload-jd \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Backend Engineer\",\"job_description\":\"We need a Python FastAPI engineer with PostgreSQL, Docker, REST APIs, and production systems experience.\"}"
```

Analyze with resume text:

```bash
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d "{\"resume_text\":\"Experience\n- Built Python APIs with FastAPI and PostgreSQL.\nSkills\nPython, FastAPI, Docker, PostgreSQL\",\"job_description\":\"Hiring Python FastAPI engineer with Docker, PostgreSQL, REST API, and cloud experience.\",\"role\":\"software_engineer\"}"
```

Optimize:

```bash
curl -X POST http://localhost:8000/api/v1/optimize \
  -H "Content-Type: application/json" \
  -d "{\"resume_text\":\"Experience\n- Worked on APIs.\nSkills\nPython, SQL\",\"job_description\":\"Need Python FastAPI engineer with Docker, PostgreSQL, REST API, CI/CD, and scalable backend experience.\"}"
```

Response shape:

```json
{
  "ats_score": 84,
  "missing_keywords": [],
  "semantic_match_score": 91,
  "keyword_match_score": 72,
  "rewritten_bullets": [],
  "recruiter_suggestions": [],
  "formatting_warnings": []
}
```

## Configuration

Environment variables are centralized in `app/core/config.py`.

Key values:

- `OLLAMA_MODEL`: `phi3` by default. Set to `qwen2.5:3b` if preferred.
- `EMBEDDING_MODEL_NAME`: `BAAI/bge-small-en-v1.5`.
- `ENABLE_SEMANTIC_EMBEDDINGS`: defaults to `false` for 512 MB hosts; use `true` on larger instances for full semantic scoring.
- `ENABLE_BM25`: defaults to `false` for 512 MB hosts; use `true` on larger instances for rank-bm25 retrieval.
- `QDRANT_URL`: Qdrant endpoint.
- `POSTGRES_DSN`: async SQLAlchemy PostgreSQL DSN.

## Notes

- `/analyze` accepts either `parsed_resume` from the host Resume Engine or raw `resume_text`.
- `/upload-resume` supports PDF parsing with `pdfplumber`, `spaCy`, and `pyresparser` fallback extraction.
- Qdrant indexing is best-effort from API calls so analysis can still return if vector infrastructure is temporarily unavailable.
- Ollama generation has deterministic fallback behavior for offline tests or when the model is not running.

## Tests

```bash
pytest
```
