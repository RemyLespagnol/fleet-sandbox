"""Fetch a text resource over HTTP."""

import urllib.request


class FetchError(Exception):
    pass


def fetch(url: str, opener=urllib.request.urlopen) -> str:
    """GET `url` and return its body as text.

    `opener` is injectable so tests never touch the network.
    """
    if not url.startswith(("http://", "https://")):
        raise FetchError(f"unsupported URL: {url}")
    try:
        with opener(url) as response:
            charset = response.headers.get_content_charset() or "utf-8"
            return response.read().decode(charset)
    except OSError as e:
        raise FetchError(f"{url}: {e}") from e
