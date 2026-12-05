"""Deprecated helpers kept for old callers. Nothing in the package uses them."""

from .slugify import slugify


def make_slug(text: str) -> str:
    """Old name of slugify, kept for compatibility."""
    return slugify(text)


def parse(text: str) -> list[str]:
    """Split on commas and strip; the old configuration format."""
    return [part.strip() for part in text.split(",") if part.strip()]
