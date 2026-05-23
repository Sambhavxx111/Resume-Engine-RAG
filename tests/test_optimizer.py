import pytest

from app.llm.bullet_rewriter import rewrite_bullets


class FailingClient:
    async def generate_json(self, prompt, system=None, fallback=None):
        return fallback


@pytest.mark.asyncio
async def test_bullet_rewriter_has_deterministic_fallback():
    result = await rewrite_bullets(["Worked on backend APIs"], ["FastAPI", "Docker"], "Need FastAPI", FailingClient())
    assert result[0]["rewritten"].startswith("Delivered")
    assert "FastAPI" in result[0]["rewritten"]

