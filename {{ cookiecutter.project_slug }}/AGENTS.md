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
- Plain elements such as `table`, `form` or `details` look finished in a `Page`, without a class or CSS. Use the catalog (`ludic.catalog.layouts`, `forms`, `messages`, ...) for what HTML does not have. Change colors, fonts and sizes in the theme.
- The HTTP methods of an `Endpoint` (`get`, `post`, `put`, ...) are class methods that usually return `Self`; `render()` builds the HTML.
- Read form data with a handler parameter typed `Parser[SomeAttrs]` and call `.validate()`. The `errors` of its `ValidationError` have a message for each wrong field.
- In links and `hx_*` attributes, use `request.url_path_for(handler, id=1)`, not `url_for`, so a forged Host header cannot change them. Add a query string after the path.

## Documentation

- [llms.txt](https://getludic.dev/llms.txt): an index of the documentation, the catalog and the examples
- [Guide for agents](https://github.com/getludic/ludic/blob/main/skills/ludic/SKILL.md): elements, components, the catalog, handlers, forms and htmx, with an example of an application
