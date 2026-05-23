import httpx

from app.core.config import get_settings
from app.utils.helpers import safe_json_loads


class OllamaClient:
    def __init__(self, base_url: str | None = None, model: str | None = None) -> None:
        settings = get_settings()
        self.base_url = (base_url or settings.ollama_base_url).rstrip("/")
        self.model = model or settings.ollama_model
        self.timeout = settings.ollama_timeout

    async def generate(self, prompt: str, system: str | None = None, model: str | None = None) -> str:
        payload = {
            "model": model or self.model,
            "prompt": prompt,
            "system": system or "",
            "stream": False,
            "format": "json",
            "options": {"temperature": 0.2, "top_p": 0.9},
        }
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(f"{self.base_url}/api/generate", json=payload)
            response.raise_for_status()
            return str(response.json().get("response", "{}"))

    async def generate_json(self, prompt: str, system: str | None = None, fallback: dict | None = None) -> dict:
        try:
            raw = await self.generate(prompt, system)
            return safe_json_loads(raw, fallback or {})
        except (httpx.HTTPError, ValueError) as exc:
            return {"error": f"Ollama generation unavailable: {exc}", **(fallback or {})}

