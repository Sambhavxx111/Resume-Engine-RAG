BULLET_REWRITE_SYSTEM = (
    "You are an ATS resume optimization engine. Return only JSON. "
    "Rewrite resume bullets for truthful, concise, recruiter-grade impact. "
    "Do not invent employers, dates, credentials, metrics, or technologies."
)

BULLET_REWRITE_TEMPLATE = """
Return JSON with key "rewritten_bullets" as a list of objects:
{{"original": "...", "rewritten": "...", "keywords_used": ["..."], "reason": "..."}}

Target job keywords: {keywords}
Job description excerpt: {job_description}
Resume bullets:
{bullets}
"""

SUGGESTIONS_SYSTEM = (
    "You are a senior recruiter and ATS quality reviewer. Return only JSON with "
    "a recruiter_suggestions list. Suggestions must be specific, actionable, and honest."
)

SUGGESTIONS_TEMPLATE = """
Create recruiter-style improvement suggestions for this resume against the role.
Include gaps, impact improvements, missing metrics, and role-alignment issues.

ATS score: {ats_score}
Missing keywords: {missing_keywords}
Relevant resume context: {resume_context}
Job description: {job_description}
"""

SUMMARY_TEMPLATE = """
Return JSON with "optimized_summary" containing a 2-4 sentence resume summary tailored to the role.
Do not invent facts.

Resume facts:
{resume_context}

Job description:
{job_description}
"""

