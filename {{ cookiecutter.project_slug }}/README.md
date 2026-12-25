# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Running the App

The app needs Python 3.14 or newer.

Using UV (recommended):

```
uv sync
uv run uvicorn --reload src.main:app
```

Or without UV:

```
pip install -e .
uvicorn --reload src.main:app
```

## Running the Tests

Using UV (recommended):

```
uv run pytest
```

Or without UV (needs pip 25.1 or newer):

```
pip install --group dev
pytest
```

## Checking the Types

```
uv run mypy src tests
```

The rules for coding agents are in [AGENTS.md](AGENTS.md).
