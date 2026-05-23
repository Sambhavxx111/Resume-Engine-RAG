from app.embeddings.embedding_model import get_embedding_model
from app.core.config import get_settings


def semantic_match_score(resume_text: str, jd_text: str) -> float:
    if not resume_text.strip() or not jd_text.strip():
        return 0.0
    if not get_settings().enable_semantic_embeddings:
        return 0.0
    try:
        import numpy as np
        from sklearn.metrics.pairwise import cosine_similarity

        model = get_embedding_model()
        resume_vec, jd_vec = model.embed([resume_text, jd_text])
        score = cosine_similarity(np.asarray([resume_vec]), np.asarray([jd_vec]))[0][0]
        return round(max(0.0, min(1.0, float(score))) * 100, 2)
    except Exception:
        return 0.0
