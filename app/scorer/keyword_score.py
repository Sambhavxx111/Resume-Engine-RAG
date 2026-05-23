from app.skills.skill_extractor import extract_skills
from app.utils.tokenizer import word_tokens


def keyword_coverage(resume_text: str, jd_keywords: list[str], jd_text: str = "") -> dict:
    keywords = list(dict.fromkeys([*jd_keywords, *extract_skills(jd_text)]))
    resume_terms = set(word_tokens(resume_text)) | {s.lower() for s in extract_skills(resume_text)}
    matched = [kw for kw in keywords if kw.lower() in resume_terms or kw.lower() in resume_text.lower()]
    missing = [kw for kw in keywords if kw not in matched]
    score = round((len(matched) / len(keywords)) * 100, 2) if keywords else 0.0
    return {"score": score, "matched_keywords": matched, "missing_keywords": missing}

