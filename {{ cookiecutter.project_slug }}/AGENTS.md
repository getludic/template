# {{ cookiecutter.project_name }}

A web app built with [Ludic](https://getludic.dev), typed HTML components in Python, and htmx. It needs Python 3.14+.

## Commands

```bash
uv sync                                # install the dependencies
uv run uvicorn --reload src.main:app   # run the app on http://127.0.0.1:8000
uv run mypy src tests                  # check the types
uv run pytest                          # run the tests
```

Run mypy after each edit and fix what it reports. The Ludic plugin set in `pyproject.toml` checks the children and attributes of every component.

## Structure

- `src/main.py` creates the app and sets the theme. Import new endpoint modules at its end, otherwise their routes are not registered.
- `src/pages.py` contains `Page`, the layout of every page.
- `src/components.py` contains the components.
- `src/endpoints/` contains the routes.

## Ludic rules

- Mix text with elements in t-strings, not f-strings: `p(t"Hello {b('World')}!")`.
- Text is escaped. Wrap only trusted HTML in `Safe`, never user input.
- Prefer the catalog (`ludic.catalog.layouts`, `forms`, `tables`, ...) to raw elements such as `div`, `form` or `table`. Change its look through the theme, not with CSS.
- The HTTP methods of an `Endpoint` (`get`, `post`, `put`, ...) are class methods that usually return `Self`; `render()` builds the HTML.
- Read form data with a handler parameter typed `Parser[SomeAttrs]` and call `.validate()`.
- In links and `hx_*` attributes, use `request.url_path_for(...)` or the `.path` of `url_for(...)`, so a forged Host header cannot change them. Add a query string after the path.

## Documentation

- [llms.txt](https://getludic.dev/llms.txt): an index of the documentation, the catalog and the examples
- [ludic-components skill](https://github.com/getludic/ludic/blob/main/skills/ludic-components/SKILL.md): components, the catalog, themes and type checking
- [ludic-web skill](https://github.com/getludic/ludic/blob/main/skills/ludic-web/SKILL.md): endpoints, forms, htmx responses and safe URLs
