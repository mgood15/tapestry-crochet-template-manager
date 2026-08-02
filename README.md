# Tapestry Crochet Template Manager

A personal tool for managing tapestry crochet graphs and reusable templates,
with plans to generate graphs from a purpose-built template language.

## Development

This project uses [Poetry](https://python-poetry.org/) for dependency and
packaging management.

```powershell
py -m poetry install
py -m poetry run pytest
py -m poetry run ruff check .
py -m poetry run mypy src
py -m poetry run tapestry-manager
```

The package uses a `src/` layout and currently targets Python 3.12 through
3.14.
