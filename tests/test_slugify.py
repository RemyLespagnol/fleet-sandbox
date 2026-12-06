import pytest

from fleet_sandbox.legacy import make_slug, parse
from fleet_sandbox.slugify import slugify


def test_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_separator():
    assert slugify("a b  c", sep="_") == "a_b_c"


def test_empty_separator_refused():
    with pytest.raises(ValueError):
        slugify("a b", sep="")


def test_max_length_cuts_on_a_word():
    assert slugify("one two three", max_length=9) == "one-two"


def test_max_length_inside_a_word():
    assert slugify("abcdefghij", max_length=4) == "abcd"


def test_digits_kept():
    assert slugify("Release 2.0 notes") == "release-2-0-notes"


def test_legacy_alias():
    assert make_slug("A B") == "a-b"


def test_legacy_parse():
    assert parse(" a, b ,, c ") == ["a", "b", "c"]


def test_many_titles():
    titles = [f"Title number {i} of the batch" for i in range(20000)]
    assert all(slugify(t).startswith("title-number-") for t in titles)


def test_accented_letters_transliterated():
    assert slugify("Crème brûlée") == "creme-brulee"
