from app.llm.bullet_rewriter import rewrite_bullets
from app.llm.suggestions_engine import recruiter_suggestions
from app.llm.summary_generator import optimized_summary


async def optimize_resume_payload(parsed_resume: dict, parsed_jd: dict, score: dict, retrieved_context: list[dict]) -> dict:
    bullets = score.get("metric_improvement_candidates") or parsed_resume.get("bullets", [])
    rewritten = await rewrite_bullets(bullets, score.get("missing_keywords", []), parsed_jd.get("raw_text", ""))
    suggestions = await recruiter_suggestions(score, retrieved_context, parsed_jd)
    summary = await optimized_summary("\n".join(item.get("text", "") for item in retrieved_context[:6]) or parsed_resume.get("raw_text", ""), parsed_jd.get("raw_text", ""))
    return {
        "rewritten_bullets": rewritten,
        "optimized_summary": summary,
        "recruiter_suggestions": suggestions,
    }

