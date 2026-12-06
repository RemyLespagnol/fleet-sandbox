import pytest

from fleet_sandbox.stats import median, render, stdev, summarize


def test_median_odd_even():
    assert median([3, 1, 2]) == 2
    assert median([4, 1, 3, 2]) == 2.5


def test_median_empty():
    with pytest.raises(ValueError):
        median([])


def test_stdev():
    assert stdev([5]) == 0
    assert round(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 4) == 2.1381


def test_summarize_and_render():
    s = summarize([1, 2, 3, 4])
    assert (s.count, s.mean, s.minimum, s.maximum) == (4, 2.5, 1, 4)
    assert render(s).splitlines()[0] == "count   4"


def test_summarize_empty():
    with pytest.raises(ValueError):
        summarize([])


def test_distinct_rendered():
    s = summarize([1, 2, 2, 3, 3, 3])
    assert s.distinct == 3
    assert render(s).splitlines()[-1] == "distinct 3"
