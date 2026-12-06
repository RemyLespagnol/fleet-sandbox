import io

import pytest

from fleet_sandbox.fetch import FetchError, fetch


class FakeResponse(io.BytesIO):
    class headers:
        @staticmethod
        def get_content_charset():
            return "utf-8"


def test_fetch_reads_body():
    assert fetch("https://example.invalid/x", opener=lambda url, timeout: FakeResponse(b"body")) == "body"


def test_fetch_rejects_other_schemes():
    with pytest.raises(FetchError):
        fetch("file:///etc/hosts")


def test_fetch_wraps_errors():
    def boom(url, timeout):
        raise OSError("down")

    with pytest.raises(FetchError, match="down"):
        fetch("http://example.invalid", opener=boom)


def test_fetch_passes_default_timeout_to_opener():
    seen = {}

    def opener(url, timeout):
        seen["timeout"] = timeout
        return FakeResponse(b"x")

    fetch("https://example.invalid", opener=opener)
    assert seen["timeout"] == 5


def test_fetch_passes_custom_timeout_to_opener():
    seen = {}

    def opener(url, timeout):
        seen["timeout"] = timeout
        return FakeResponse(b"x")

    fetch("https://example.invalid", opener=opener, timeout=2)
    assert seen["timeout"] == 2
