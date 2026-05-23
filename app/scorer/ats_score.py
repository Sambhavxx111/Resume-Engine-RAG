from typing import Any

from app.scorer.experience_score import experience_alignment
from app.scorer.final_score import combine_scores
from app.scorer.keyword_score import keyword_coverage
from app.scorer.readability_score import missing_metrics, readability_score
from app.scorer.semantic_score import semantic_match_score


def compute_ats_score(parsed_resume: dict[str, Any], parsed_jd: dict[str, Any], role: str | None = None) -> dict[str, Any]:
    resume_text = parsed_resume.get("raw_text", "")
    jd_text = parsed_jd.get("raw_text", "")
    keyword = keyword_coverage(resume_text, parsed_jd.get("keywords", []), jd_text)
    semantic = semantic_match_score(resume_text, jd_text)
    formatting_warnings = parsed_resume.get("formatting_warnings", [])
    formatting_score = max(35.0, 100.0 - (len(formatting_warnings) * 12.5))
    experience = experience_alignment(float(parsed_resume.get("years_of_experience") or 0.0), jd_text)
    readability = readability_score(resume_text)
    score = combine_scores(
        {
            "keyword": keyword["score"],
            "semantic": semantic,
            "experience": experience,
            "formatting": formatting_score,
            "readability": readability,
        },
        role,
    )
    suggestions = []
    if keyword["missing_keywords"]:
        suggestions.append("Add truthful evidence for the highest-priority missing keywords.")
    if formatting_warnings:
        suggestions.append("Simplify ATS-unfriendly formatting before submitting.")
    metric_gaps = missing_metrics(parsed_resume.get("bullets", []))
    if metric_gaps:
        suggestions.append("Add measurable outcomes to experience bullets where accurate.")

    return {
        "ats_score": score,
        "missing_keywords": keyword["missing_keywords"][:30],
        "semantic_match_score": semantic,
        "keyword_match_score": keyword["score"],
        "experience_alignment_score": experience,
        "readability_score": readability,
        "formatting_score": round(formatting_score, 2),
        "matched_keywords": keyword["matched_keywords"],
        "formatting_warnings": formatting_warnings,
        "metric_improvement_candidates": metric_gaps,
        "improvement_suggestions": suggestions,
    }

