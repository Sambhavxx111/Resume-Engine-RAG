from app.core.constants import DEFAULT_ROLE_WEIGHTS, ROLE_WEIGHT_PRESETS
from app.utils.helpers import clamp


def combine_scores(scores: dict[str, float], role: str | None = None) -> int:
    weights = ROLE_WEIGHT_PRESETS.get((role or "").lower().replace(" ", "_"), DEFAULT_ROLE_WEIGHTS)
    weighted = sum(scores.get(key, 0.0) * weight for key, weight in weights.items())
    return int(round(clamp(weighted)))

