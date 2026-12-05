# Contributing

- Every change comes with a test, and `pytest` and `ruff check .` pass.
- **Any user-visible change** (a new option, a new output, a changed default) adds a line under `## Unreleased` in
  `CHANGELOG.md`. A pull request without that line is not merged.
- Keep the package dependency-free: the standard library only.
