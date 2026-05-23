from app.core.prompts import SUGGESTIONS_SYSTEM, SUGGESTIONS_TEMPLATE
from app.llm.ollama_client import OllamaClient


async def recruiter_suggestions(score: dict, retrieved_context: list[dict], parsed_jd: dict, client: OllamaClient | None = None) -> list[str]:
    fallback = {
        "recruiter_suggestions": _fallback_suggestions(score),
    }
    prompt = SUGGESTIONS_TEMPLATE.format(
        ats_score=score.get("ats_score"),
        missing_keywords=", ".join(score.get("missing_keywords", [])[:25]),
        resume_context="\n".join(item.get("text", "") for item in retrieved_context[:6]),
        job_description=parsed_jd.get("raw_text", "")[:3000],
    )
    result = await (client or OllamaClient()).generate_json(prompt, SUGGESTIONS_SYSTEM, fallback)
    suggestions = result.get("recruiter_suggestions", fallback["recruiter_suggestions"])
    return [str(item) for item in suggestions][:12]


def _fallback_suggestions(score: dict) -> list[str]:
    suggestions = list(score.get("improvement_suggestions", []))
    if score.get("semantic_match_score", 0) < 70:
        suggestions.append("Reframe top experience bullets around the target role's responsibilities.")
    if score.get("keyword_match_score", 0) < 75:
        suggestions.append("Add missing tools and domain terms only where they are backed by actual experience.")
    return suggestions[:8]

