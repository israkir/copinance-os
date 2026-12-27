# Copinance OS

Copinance OS is a Python research library and command-line tool. Deterministic analysis covers
equities, listed options, aggregate positioning and macro context. Question-driven analysis
uses a configured model to interpret tool results. It is for information only, not investment advice.
The [Copinance](https://copinance.com/) products are separate applications.

## Start from source

With Python 3.12 or later, run these commands from this checkout:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
copinance --help
copinance version
```

```bash
copinance analyze equity AAPL
copinance analyze positioning SPY --window near
copinance market --json quote AAPL
```

Deterministic commands can fetch market data. Configure an LLM provider before running a
question-driven command such as `copinance "What is driving volatility?"`. See
[configuration](docs/pages/getting-started/configuration.mdx) for model and data settings and
[CLI reference](docs/pages/user-guide/cli.mdx) for options and output formats.

## Embed the library

Use `create_container()` as the composition root. Storage defaults to memory and caching to a
no-op. Pass configuration or host-owned dependencies explicitly. See the
[library guide](docs/pages/getting-started/library.mdx) and
[API reference](docs/pages/developer-guide/api-reference.mdx).

## Develop

Run `make lint format-check type-check test-unit`. The integration tests can contact external
services. Use `make docs-serve` to run the [documentation site](docs/README.md).

See [CONTRIBUTING](CONTRIBUTING.md), [CHANGELOG](CHANGELOG.md) and [LICENSE](LICENSE).
