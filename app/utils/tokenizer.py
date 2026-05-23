import re

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in", "is", "it",
    "of", "on", "or", "that", "the", "to", "with", "will", "you", "your",
    "candidate", "candidates", "role", "requiring", "require", "requires", "required",
    "should", "strong", "using", "use", "work", "works", "working",
}


def word_tokens(text: str) -> list[str]:
    tokens = []
    for token in re.findall(r"[A-Za-z][A-Za-z0-9+#.]{1,}", text or ""):
        cleaned = token.lower().strip(".:,;()[]{}")
        if cleaned and cleaned not in STOPWORDS:
            tokens.append(cleaned)
    return tokens


def sentence_split(text: str) -> list[str]:
    pieces = re.split(r"(?<=[.!?])\s+|\n+", text or "")
    return [p.strip(" -\t") for p in pieces if len(p.strip()) > 2]
