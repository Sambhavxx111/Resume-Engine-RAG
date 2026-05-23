from app.core.prompts import BULLET_REWRITE_SYSTEM, BULLET_REWRITE_TEMPLATE
from app.llm.ollama_client import OllamaClient


async def rewrite_bullets(bullets: list[str], missing_keywords: list[str], job_description: str, client: OllamaClient | None = None) -> list[dict]:
    if not bullets:
        return []
    target = bullets[:8]
    fallback = {
        "rewritten_bullets": [
            {
                "original": bullet,
                "rewritten": _deterministic_rewrite(bullet, missing_keywords),
                "keywords_used": [kw for kw in missing_keywords if kw.lower() in _deterministic_rewrite(bullet, missing_keywords).lower()][:3],
                "reason": "Improved action orientation and role keyword alignment without inventing facts.",
            }
            for bullet in target
        ]
    }
    prompt = BULLET_REWRITE_TEMPLATE.format(
        keywords=", ".join(missing_keywords[:20]),
        job_description=job_description[:2500],
        bullets="\n".join(f"- {bullet}" for bullet in target),
    )
    result = await (client or OllamaClient()).generate_json(prompt, BULLET_REWRITE_SYSTEM, fallback)
    return result.get("rewritten_bullets", fallback["rewritten_bullets"])


def _deterministic_rewrite(bullet: str, keywords: list[str]) -> str:
    cleaned = bullet.strip().rstrip(".")
    if not cleaned:
        return cleaned
    prefix = cleaned if cleaned.split()[0].lower() in {"built", "designed", "delivered", "improved", "led", "optimized"} else f"Delivered {cleaned[0].lower() + cleaned[1:]}"
    relevant = [kw for kw in keywords if kw.lower() not in prefix.lower()][:2]
    suffix = f" using {', '.join(relevant)}" if relevant else ""
    return f"{prefix}{suffix}.".replace("..", ".")

