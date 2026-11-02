# copinance-os

The one contract for every human and agent working here. This is a standalone library plus CLI —
a deterministic financial research engine with an LLM explanation layer on top — not a hosted
product. It is consumed by `copinance-options` (pinned to a git commit; see "No releases yet"
below) but has no dependency of its own on any other Copinance repository.

Start with [`README.md`](README.md) and the [manifesto](MANIFESTO.md) for the project's intent;
[`docs/pages/developer-guide/architecture.mdx`](docs/pages/developer-guide/architecture.mdx) for
the hexagonal layering (`domain` / `data` / `infra` / `core` / `interfaces`).

## Commands (repo root)

```bash
pip install -e ".[dev]"
ruff check src/ tests/
black --check src/ tests/
mypy src/
pytest -m unit --cov=copinance_os
pytest -m integration --cov=copinance_os --cov-append   # network-touching; CI runs it separately
```

## Rules

1. **Deterministic domain, no invented numbers.** Indicators, Greeks, and regime logic are pure
   and testable. An uncomputable metric is `null`, never a synthetic zero or guess.
2. **LLMs explain; they do not replace domain math.** The explanation layer reasons over tool
   outputs; it never substitutes for pricing, risk, or data-ingestion code.
3. **Pydantic models at boundaries.** No untyped DataFrames crossing module lines.
4. **No releases yet.** `CHANGELOG.md`'s Release Strategy note is current: every change stays in
   `[Unreleased]` until the project stabilizes. `release.yml` exists but intentionally cuts
   nothing yet — do not tag a version without checking that note first.
5. **Strict typing.** `mypy src/` stays clean; `ruff` + `black` are the formatters.

## Ask first

A new dependency, cutting an actual tagged release (see Rule 4), anything that sends data off
this machine, and anything that assumes a relationship with another Copinance repository beyond
being a library `copinance-options` happens to import.

## Working agreement

- Make the smallest change that solves the problem; match surrounding style.
- Verify before saying done: lint, format-check, mypy, unit tests. Report what you ran and what
  failed; integration tests are opt-in (network-touching), never assumed to have run.
- Commit and push only when asked. Conventional Commits, imperative, at most 72 characters.
