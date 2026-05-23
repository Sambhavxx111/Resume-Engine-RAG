from pathlib import Path

from app.parser.jd_parser import parse_job_description
from app.parser.resume_parser import parse_resume


class ResumeService:
    def parse_resume_pdf(self, path: str | Path) -> dict:
        return parse_resume(path)

    def parse_job_description_text(self, text: str) -> dict:
        return parse_job_description(text)

