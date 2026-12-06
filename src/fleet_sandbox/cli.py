"""The fleet-sandbox command."""

import argparse
import sys
import time

from . import __version__
from .fetch import FetchError, fetch
from .slugify import slugify
from .stats import render, summarize
from .util import parse_numbers


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="fleet-sandbox", description="A synthetic toolbox.")
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("slug", help="print the slug of a title")
    s.add_argument("text")
    s.add_argument("--sep", default="-", help="the word separator")
    s.add_argument("--max-length", type=int, help="cut the slug to this length")
    st = sub.add_parser("stats", help="summary statistics of numbers")
    st.add_argument("numbers", nargs="+")
    f = sub.add_parser("fetch", help="print a URL's body")
    f.add_argument("url")
    sub.add_parser("about", help="print the version")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "slug":
            print(slugify(args.text, sep=args.sep, max_length=args.max_length))
        elif args.command == "stats":
            start = time.perf_counter()
            out = render(summarize(parse_numbers(args.numbers)))
            print(out)
            print(f"elapsed  {time.perf_counter() - start:.6f}s")
        elif args.command == "fetch":
            print(fetch(args.url))
        else:
            print(f"fleet-sandbox {__version__}")
    except (ValueError, FetchError) as e:
        print(f"fleet-sandbox: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
