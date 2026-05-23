from dataclasses import dataclass

from app.parser.section_splitter import extract_bullets
from app.utils.text_cleaner import clean_text


@dataclass(frozen=True)
class TextChunk:
    text: str
    metadata: dict[str, str | int | float]


def _pack(lines: list[str], max_chars: int) -> list[str]:
    chunks: list[str] = []
    current = ""
    for line in lines:
        candidate = f"{current}\n{line}".strip()
        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = line[:max_chars]
    if current:
        chunks.append(current)
    return chunks


def chunk_sections(sections: dict[str, str], source_id: str, max_chars: int = 500, min_chars: int = 80) -> list[TextChunk]:
    chunks: list[TextChunk] = []
    for section, content in sections.items():
        cleaned = clean_text(content)
        if not cleaned:
            continue
        units = extract_bullets(cleaned) if section == "experience" else cleaned.splitlines()
        if not units:
            units = [cleaned]
        for index, text in enumerate(_pack([u for u in units if u.strip()], max_chars)):
            if len(text) < min_chars and len(cleaned) > max_chars:
                continue
            chunks.append(TextChunk(text=text, metadata={"source_id": source_id, "section": section, "chunk_index": index}))
    return chunks

