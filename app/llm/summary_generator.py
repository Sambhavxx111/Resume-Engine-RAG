from app.core.prompts import SUMMARY_TEMPLATE
from app.llm.ollama_client import OllamaClient


async def optimized_summary(resume_context: str, job_description: str, client: OllamaClient | None = None) -> str | None:
    fallback_summary = _fallback_summary(resume_context)
    result = await (client or OllamaClient()).generate_json(
        SUMMARY_TEMPLATE.format(resume_context=resume_context[:2500], job_description=job_description[:2500]),
        fallback={"optimized_summary": fallback_summary},
    )
    return result.get("optimized_summary") or fallback_summary


def _fallback_summary(resume_context: str) -> str:
    first = " ".join(resume_context.split()[:45])
    return f"Results-focused professional with experience across {first}." if first else ""

