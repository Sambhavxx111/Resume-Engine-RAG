import re

from app.skills.skill_normalizer import load_skill_dictionary, normalize_skills


def extract_skills(text: str) -> list[str]:
    lowered = f" {text.lower()} "
    found: list[str] = []
    for canonical, aliases in load_skill_dictionary().items():
        for alias in {canonical, *aliases}:
            pattern = r"(?<![a-z0-9+#.])" + re.escape(alias.lower()) + r"(?![a-z0-9+#.])"
            if re.search(pattern, lowered):
                found.append(canonical)
                break
    return normalize_skills(found)

