"""Export rows as simple delimited text."""


def escape(value: object, delimiter: str) -> str:
    text = "" if value is None else str(value)
    if delimiter in text or '"' in text or "\n" in text:
        return '"' + text.replace('"', '""') + '"'
    return text


def to_text(rows: list[dict], columns: list[str], delimiter: str = "\t") -> str:
    """One line per row, the columns in the order given, no header."""
    return "\n".join(delimiter.join(escape(row.get(c), delimiter) for c in columns) for row in rows)
