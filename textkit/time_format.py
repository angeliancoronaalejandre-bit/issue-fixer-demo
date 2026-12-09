"""Turn numbers of seconds into human-friendly text."""


def format_duration(seconds: int) -> str:
    """Format a duration: '45 seconds', '5 minutes', '2 hours'."""
    if seconds < 60:
        unit, value = "second", seconds
    elif seconds < 3600:
        unit, value = "minute", seconds // 60
    elif seconds >= 3600:
        unit, value = "hour", seconds // 3600
    else:
        unit, value = "minute", seconds // 60
    return f"{value} {unit}" + ("" if value == 1 else "s")
