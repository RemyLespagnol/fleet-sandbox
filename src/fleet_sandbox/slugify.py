"""Turn a title into a URL slug."""

import re
import unicodedata

from .util import collapse

_NOT_WORD = re.compile(r"[^a-z0-9]+")


def slugify(text: str, sep: str = "-", max_length: int | None = None) -> str:
    """Lowercase `text`, transliterate accented letters to ASCII, keep letters and digits, join the words with `sep`.

    `max_length` cuts the slug on a word boundary when it can.
    """
    if not sep:
        raise ValueError("sep must not be empty")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    words = _NOT_WORD.split(text.lower())
    slug = sep.join(w for w in words if w)
    if max_length is not None and len(slug) > max_length:
        cut = slug[:max_length]
        slug = cut.rsplit(sep, 1)[0] if sep in cut else cut
    return collapse(slug, sep)
