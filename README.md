# bitly

A Python project.

## Setup

Uses [uv](https://docs.astral.sh/uv/) for environment and dependency management.
Python 3.12 is installed automatically into `.venv`.

```bash
uv sync            # create/refresh the virtualenv from pyproject.toml
```

## Run

```bash
uv run bitly       # runs the `main()` entry point
# or
uv run python -m bitly
```

## Test

```bash
uv run pytest
```

## Add dependencies

```bash
uv add <package>            # runtime dependency
uv add --dev <package>      # dev-only dependency (e.g. pytest)
```

## Layout

```
src/bitly/__init__.py   # package code (entry point: main())
tests/                  # pytest tests
pyproject.toml          # project + dependency config
```
