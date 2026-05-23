RESUME_COLLECTION_VECTOR_SIZE = 384

DEFAULT_ROLE_WEIGHTS: dict[str, float] = {
    "keyword": 0.26,
    "semantic": 0.28,
    "experience": 0.18,
    "formatting": 0.14,
    "readability": 0.14,
}

ROLE_WEIGHT_PRESETS: dict[str, dict[str, float]] = {
    "software_engineer": {
        "keyword": 0.24,
        "semantic": 0.30,
        "experience": 0.20,
        "formatting": 0.12,
        "readability": 0.14,
    },
    "data_scientist": {
        "keyword": 0.28,
        "semantic": 0.30,
        "experience": 0.18,
        "formatting": 0.10,
        "readability": 0.14,
    },
}

ACTION_VERBS = {
    "built",
    "designed",
    "delivered",
    "improved",
    "increased",
    "launched",
    "led",
    "optimized",
    "reduced",
    "scaled",
}

