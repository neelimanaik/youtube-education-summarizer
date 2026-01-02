import re
from collections import Counter

def _tokenize(text: str):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.split()


def compression_ratio(original_text: str, summary_text: str) -> float:
    original_len = len(_tokenize(original_text))
    summary_len = len(_tokenize(summary_text))

    if original_len == 0:
        return 0.0

    return round(summary_len / original_len, 4)


def coverage_score(original_text: str, summary_text: str, top_k: int = 20) -> float:
    original_tokens = _tokenize(original_text)
    summary_tokens = set(_tokenize(summary_text))

    if not original_tokens:
        return 0.0

    freq = Counter(original_tokens)
    top_keywords = {word for word, _ in freq.most_common(top_k)}

    covered = top_keywords.intersection(summary_tokens)

    return round(len(covered) / len(top_keywords), 4)
