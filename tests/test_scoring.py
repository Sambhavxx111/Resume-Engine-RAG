from app.scorer.experience_score import experience_alignment
from app.scorer.keyword_score import keyword_coverage
from app.scorer.readability_score import missing_metrics


def test_keyword_coverage_detects_missing_terms():
    result = keyword_coverage("Python FastAPI backend", ["python", "docker", "fastapi"])
    assert result["score"] > 60
    assert "docker" in result["missing_keywords"]


def test_experience_alignment_caps_at_100():
    assert experience_alignment(6, "Requires 3 years experience") == 100


def test_missing_metrics_finds_unquantified_bullets():
    assert missing_metrics(["Built APIs", "Reduced latency by 30%"]) == ["Built APIs"]

