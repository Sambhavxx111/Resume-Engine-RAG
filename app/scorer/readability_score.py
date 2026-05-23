from app.utils.tokenizer import sentence_split, word_tokens


def readability_score(text: str) -> float:
    sentences = sentence_split(text)
    tokens = word_tokens(text)
    if not sentences or not tokens:
        return 0.0
    avg_sentence = len(tokens) / len(sentences)
    penalty = 0.0
    if avg_sentence > 28:
        penalty += min(30.0, (avg_sentence - 28) * 1.5)
    if len(text) > 9000:
        penalty += 10.0
    return round(max(45.0, 100.0 - penalty), 2)


def missing_metrics(bullets: list[str]) -> list[str]:
    return [bullet for bullet in bullets if not any(char.isdigit() for char in bullet)][:10]

