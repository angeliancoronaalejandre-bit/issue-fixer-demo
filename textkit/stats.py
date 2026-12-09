"""Simple statistics about text."""


def word_count(text: str) -> int:
    """Number of words in the text."""
    return len(text.split())


def average_word_length(text: str) -> float:
    """Average number of letters per word, rounded to 2 decimals."""
    words = text.split()
    if not words:
        return 0.0
    total = sum(len(w.strip(".,!?;:")) for w in words)
    return round(total / len(words), 2)


def most_common_word(text: str) -> str:
    """The word that appears most often (case-insensitive)."""
    counts: dict[str, int] = {}
    for w in text.lower().split():
        w = w.strip(".,!?;:")
        counts[w] = counts.get(w, 0) + 1
    return max(counts, key=counts.get)
