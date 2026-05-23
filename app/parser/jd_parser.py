import re
from typing import Any

from app.skills.skill_extractor import extract_skills
from app.utils.text_cleaner import clean_text
from app.utils.tokenizer import word_tokens


def _extract_section(text: str, names: tuple[str, ...]) -> str:
    lines = text.splitlines()
    capture = False
    captured: list[str] = []
    headings = ("responsibilities", "requirements", "qualifications", "skills", "about", "benefits")
    for line in lines:
        normalized = re.sub(r"[^a-z ]", "", line.lower()).strip()
        if normalized in names:
            capture = True
            continue
        if capture and normalized in headings:
            break
        if capture:
            captured.append(line)
    return clean_text("\n".join(captured))


def parse_job_description(text: str) -> dict[str, Any]:
    cleaned = clean_text(text)
    title_match = re.search(r"(?im)^(?:job title|title|role)\s*[:\-]\s*(.+)$", cleaned)
    skills = extract_skills(cleaned)
    token_counts: dict[str, int] = {}
    for token in word_tokens(cleaned):
        if len(token) > 2:
            token_counts[token] = token_counts.get(token, 0) + 1
    keywords = sorted(token_counts, key=token_counts.get, reverse=True)[:60]
    return {
        "title": title_match.group(1).strip() if title_match else None,
        "required_skills": skills,
        "keywords": keywords,
        "responsibilities": _extract_section(cleaned, ("responsibilities", "what you will do", "duties")),
        "requirements": _extract_section(cleaned, ("requirements", "qualifications", "minimum qualifications")),
        "raw_text": cleaned,
    }

