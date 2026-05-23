import re


def required_years(jd_text: str) -> float:
    matches = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)", jd_text, flags=re.I)]
    return min(matches) if matches else 0.0


def experience_alignment(resume_years: float, jd_text: str) -> float:
    needed = required_years(jd_text)
    if needed <= 0:
        return 75.0 if resume_years else 60.0
    return round(min(100.0, (resume_years / needed) * 100), 2)

