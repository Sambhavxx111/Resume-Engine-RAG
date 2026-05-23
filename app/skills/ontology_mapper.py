SKILL_CATEGORIES = {
    "backend": {"python", "node.js", "fastapi", "django", "flask", "rest api", "graphql"},
    "frontend": {"javascript", "typescript", "react"},
    "data_ai": {"tensorflow", "pytorch", "scikit-learn", "nlp", "machine learning", "rag", "llm", "spark"},
    "cloud_devops": {"docker", "kubernetes", "aws", "azure", "gcp", "airflow"},
    "databases": {"postgresql", "mysql", "mongodb", "redis", "qdrant"},
}


def map_skill_categories(skills: list[str]) -> dict[str, list[str]]:
    lowered = {skill.lower(): skill for skill in skills}
    result: dict[str, list[str]] = {}
    for category, canonical_skills in SKILL_CATEGORIES.items():
        result[category] = sorted(lowered[s] for s in canonical_skills if s in lowered)
    return {k: v for k, v in result.items() if v}

