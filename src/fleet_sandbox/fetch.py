"""Fetch a text resource over HTTP."""

import urllib.request


class FetchError(Exception):
    pass


DEFAULT_TIMEOUT = 5  # seconds


def fetch(url: str, opener=urllib.request.urlopen, timeout: float = DEFAULT_TIMEOUT) -> str:
    """GET `url` and return its body as text.

    `opener` is injectable so tests never touch the network. `timeout`
    (seconds) is passed to the opener so a stalled server cannot hang us.
    """
    if not url.startswith(("http://", "https://")):
        raise FetchError(f"unsupported URL: {url}")
    try:
        with opener(url, timeout=timeout) as response:
            charset = response.headers.get_content_charset() or "utf-8"
            return response.read().decode(charset)
    except OSError as e:
        raise FetchError(f"{url}: {e}") from e
