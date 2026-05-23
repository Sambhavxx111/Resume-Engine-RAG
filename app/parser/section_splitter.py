import re
from collections import OrderedDict

from app.utils.text_cleaner import clean_text

SECTION_ALIASES = {
    "summary": ("summary", "profile", "professional summary", "objective"),
    "skills": ("skills", "technical skills", "core competencies", "technologies"),
    "experience": ("experience", "work experience", "professional experience", "employment", "internship", "internships"),
    "projects": ("projects", "selected projects", "project experience"),
    "education": ("education", "academic background"),
    "certifications": ("certifications", "certificates", "licenses"),
}


def split_sections(text: str) -> dict[str, str]:
    cleaned = clean_text(text)
    lines = [line.strip() for line in cleaned.splitlines() if line.strip()]
    sections: OrderedDict[str, list[str]] = OrderedDict()
    current = "header"
    sections[current] = []

    heading_lookup = {alias: key for key, aliases in SECTION_ALIASES.items() for alias in aliases}
    for line in lines:
        normalized = re.sub(r"[^a-z ]", "", line.lower()).strip()
        compact_heading = len(line) <= 40 and (line.isupper() or normalized in heading_lookup)
        if compact_heading and normalized in heading_lookup:
            current = heading_lookup[normalized]
            sections.setdefault(current, [])
            continue
        sections.setdefault(current, []).append(line)

    return {key: clean_text("\n".join(value)) for key, value in sections.items() if clean_text("\n".join(value))}


def extract_bullets(text: str) -> list[str]:
    bullets = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(("-", "*", "•", "▪")):
            bullets.append(stripped.lstrip("-*•▪ ").strip())
    if not bullets:
        bullets = [line.strip() for line in re.split(r"\n|(?<=[.!?])\s+", text) if 30 <= len(line.strip()) <= 260]
    return bullets
