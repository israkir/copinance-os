# copinance-os

A standalone research library and CLI: a deterministic financial research engine with an LLM
explanation layer on top. It is not a hosted product and depends on no other Copinance
repository. Copinance rules and the agent contract are in the
[Copinance agent contract](../copinance-platform/docs/content/agents/index.mdx); this file adds only
what is specific here. Start with [`README.md`](README.md) and the [manifesto](MANIFESTO.md).

Open work and requests to other repositories: the [Copinance backlog](../copinance-platform/docs/content/agents/backlog.mdx), with this repository's items in `backlog/`.

## Charter

**Owns:** provider-neutral research calculations (indicators, Greeks, regime logic, positioning),
provider adapters for the CLI and embedding hosts, tool definitions for the explanation layer.

**Does not own:** storage of record, users, auth, scheduling, or Copinance's market facts.
No Copinance repository depends on it today. A host that embeds it passes storage, cache and
configuration in through `create_container()`; the library assumes nothing about its host.

**Extension rule:** new analysis is a pure domain function plus a tool that exposes it. A
capability that needs a database, a user or a schedule belongs in a host, not here. A Copinance product that wants it again
consumes it as a pinned library and still gets market facts from Market, not from OS providers.

## Commands (repo root)

```bash
pip install -e ".[dev]"
make lint format-check type-check test-unit
pytest -m integration            # network-touching, opt-in; run only when a provider changes
```

Tests follow the [testing contract](../copinance-platform/docs/content/testing/index.mdx); the
default run is `-m unit` without coverage (`--no-cov`).

Architecture (hexagonal: `domain` / `data` / `infra` / `core` / `interfaces`) is in
[`docs/pages/developer-guide/architecture.mdx`](docs/pages/developer-guide/architecture.mdx).

## Rules specific to this repository

1. **Deterministic domain, no invented numbers.** An uncomputable metric is `null`, never a
   synthetic zero.
2. **LLMs explain; they do not replace domain math.** The explanation layer reasons over tool
   output and never substitutes for pricing, risk or ingestion.
3. **Pydantic models at boundaries.** No untyped DataFrames across module lines.
4. **No releases yet.** Every change stays in `CHANGELOG.md` `[Unreleased]`; do not tag a version.
5. Ask first before a new dependency, a tagged release, or any assumption about another Copinance
   repository (none depends on this one now).
