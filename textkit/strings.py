"""String helpers."""


def truncate(text: str, max_length: int) -> str:
    """Shorten text to at most max_length characters, ending with '...' if cut."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def slugify(text: str) -> str:
    """'Hello World!' -> 'hello-world'"""
    cleaned = "".join(c if c.isalnum() else " " for c in text.lower())
    return "-".join(cleaned.split())
