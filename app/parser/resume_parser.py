import logging
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.parser.formatter_checker import check_formatting
from app.parser.pdf_parser import extract_pdf_text
from app.parser.section_splitter import extract_bullets, split_sections
from app.skills.skill_extractor import extract_skills
from app.utils.text_cleaner import clean_text

logger = logging.getLogger(__name__)


@lru_cache
def _load_spacy():
    import spacy

    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        logger.warning("spaCy model en_core_web_sm is not installed; using blank English pipeline.")
        return spacy.blank("en")


def _pyresparser_parse(path: Path) -> dict[str, Any]:
    try:
        from pyresparser import ResumeParser

        data = ResumeParser(str(path)).get_extracted_data() or {}
        return {k: v for k, v in data.items() if v}
    except Exception as exc:
        logger.info("pyresparser fallback unavailable for %s: %s", path, exc)
        return {}


def _first_match(pattern: str, text: str) -> str | None:
    match = re.search(pattern, text, flags=re.I | re.M)
    return match.group(0).strip() if match else None


def _candidate_name(text: str) -> str | None:
    first_lines = [line.strip() for line in text.splitlines()[:6] if line.strip()]
    for line in first_lines:
        if not re.search(r"@|\d|resume|curriculum|linkedin|github", line, re.I) and 2 <= len(line.split()) <= 4:
            return line
    doc = _load_spacy()("\n".join(first_lines))
    for ent in getattr(doc, "ents", []):
        if ent.label_ == "PERSON":
            return ent.text
    return None


def _years_experience(text: str, experience_text: str = "") -> float:
    explicit = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)\s+(?:of\s+)?experience", text, flags=re.I)]
    if explicit:
        return max(explicit)
    scoped_text = experience_text or text
    date_ranges = re.findall(
        r"(?i)(?:jan|feb|mar|apr|may|jun|june|jul|july|aug|sep|sept|oct|nov|dec)[a-z]*\s+(\d{4})\s*[-–]\s*(?:(?:present|current)|(?:jan|feb|mar|apr|may|jun|june|jul|july|aug|sep|sept|oct|nov|dec)[a-z]*\s+(\d{4}))",
        scoped_text,
    )
    total_years = 0.0
    for start, end in date_ranges:
        end_year = int(end or start)
        total_years += max(0.08, end_year - int(start))
    return round(total_years, 2)


def parse_resume(path: str | Path) -> dict[str, Any]:
    pdf_path = Path(path)
    text = extract_pdf_text(pdf_path)
    parsed = _pyresparser_parse(pdf_path)
    sections = split_sections(text)
    skills = sorted(set((parsed.get("skills") or []) + extract_skills(text)))

    experience_text = sections.get("experience", "")
    result = {
        "name": parsed.get("name") or _candidate_name(text),
        "email": parsed.get("email") or _first_match(r"[\w.+-]+@[\w-]+\.[\w.-]+", text),
        "phone": parsed.get("mobile_number") or _first_match(r"(?:\+?\d[\d\s().-]{7,}\d)", text),
        "skills": skills,
        "experience": sections.get("experience", ""),
        "education": sections.get("education", ""),
        "projects": sections.get("projects", ""),
        "certifications": sections.get("certifications", ""),
        "summary": sections.get("summary", ""),
        "sections": sections,
        "bullets": extract_bullets(sections.get("experience", text)),
        "years_of_experience": parsed.get("total_experience") or _years_experience(text, experience_text),
        "formatting_warnings": check_formatting(pdf_path, text),
        "raw_text": clean_text(text),
    }
    return result
