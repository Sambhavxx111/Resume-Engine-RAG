import json
from functools import lru_cache
from pathlib import Path

from rapidfuzz import fuzz, process


@lru_cache
def load_skill_dictionary() -> dict[str, list[str]]:
    path = Path(__file__).with_name("skill_dictionary.json")
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache
def alias_to_canonical() -> dict[str, str]:
    mapping: dict[str, str] = {}
    for canonical, aliases in load_skill_dictionary().items():
        mapping[canonical.lower()] = canonical
        for alias in aliases:
            mapping[alias.lower()] = canonical
    return mapping


def normalize_skill(skill: str, threshold: int = 88) -> str:
    raw = " ".join(skill.strip().lower().replace("_", " ").split())
    mapping = alias_to_canonical()
    if raw in mapping:
        return mapping[raw]
    match = process.extractOne(raw, mapping.keys(), scorer=fuzz.WRatio)
    if match and match[1] >= threshold:
        return mapping[match[0]]
    return skill.strip()


def normalize_skills(skills: list[str]) -> list[str]:
    seen: set[str] = set()
    normalized: list[str] = []
    for skill in skills:
        item = normalize_skill(skill)
        key = item.lower()
        if item and key not in seen:
            normalized.append(item)
            seen.add(key)
    return sorted(normalized, key=str.lower)

