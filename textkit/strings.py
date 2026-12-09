"""String helpers."""


def truncate(text: str, max_length: int) -> str:
    """Shorten text to at most max_length characters, ending with '...' if cut."""
    if len(text) <= max_length:
        return text
    if max_length < 3:
        return "..."[:max(max_length, 0)]
    return text[:max_length - 3] + "..."


def slugify(text: str) -> str:
    """'Hello World!' -> 'hello-world'"""
    cleaned = "".join(c if c.isalnum() else " " for c in text.lower())
    return "-".join(cleaned.split())
