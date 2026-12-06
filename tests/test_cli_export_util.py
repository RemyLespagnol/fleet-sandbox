import re

import pytest

from fleet_sandbox.cli import main
from fleet_sandbox.export import escape, to_text
from fleet_sandbox.util import chunks, collapse, parse_numbers


def test_cli_slug(capsys):
    assert main(["slug", "Hello World", "--sep", "_"]) == 0
    assert capsys.readouterr().out == "hello_world\n"


def test_cli_stats(capsys):
    assert main(["stats", "1", "2", "3"]) == 0
    out = capsys.readouterr().out
    assert "mean    2" in out
    assert "distinct 3" in out.splitlines()


def test_cli_stats_elapsed(capsys):
    assert main(["stats", "1", "2", "3"]) == 0
    last = capsys.readouterr().out.rstrip("\n").splitlines()[-1]
    assert re.fullmatch(r"elapsed  \d+(\.\d+)?s", last)


def test_cli_bad_number(capsys):
    assert main(["stats", "x"]) == 2
    assert "not a number" in capsys.readouterr().err


def test_cli_about(capsys):
    assert main(["about"]) == 0
    assert capsys.readouterr().out.startswith("fleet-sandbox ")


def test_export():
    rows = [{"a": 1, "b": "x\ty"}, {"a": None, "b": 'q"'}]
    assert to_text(rows, ["a", "b"]) == '1\t"x\ty"\n\t"q"""'
    assert escape("plain", ",") == "plain"


def test_util():
    assert collapse("--a--b--", "-") == "a-b"
    assert chunks([1, 2, 3], 2) == [[1, 2], [3]]
    with pytest.raises(ValueError):
        chunks([1], 0)
    assert parse_numbers(["1", "2.5"]) == [1.0, 2.5]
