"""Small helpers shared by the modules."""


def collapse(text: str, sep: str) -> str:
    """Remove repeated and trailing separators."""
    while sep + sep in text:
        text = text.replace(sep + sep, sep)
    return text.strip(sep)


def chunks(items: list, size: int) -> list[list]:
    """Split `items` into lists of at most `size`."""
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i : i + size] for i in range(0, len(items), size)]


def parse_numbers(values: list[str]) -> list[float]:
    """Parse command-line numbers; a bad value names itself in the error."""
    out = []
    for v in values:
        try:
            out.append(float(v))
        except ValueError:
            raise ValueError(f"not a number: {v!r}") from None
    return out
