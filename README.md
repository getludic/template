# Ludic App Template

This is a basic cookiecutter template for [Ludic App](https://github.com/getludic/ludic).

## Using The Template

1. Install cookiecutter according to the instructions on [GitHub](https://github.com/cookiecutter/cookiecutter).
2. Run the following command to create a new project:

```bash
cookiecutter gh:getludic/template
```

Or you can use [UV](https://docs.astral.sh/uv/) to run cookiecutter:

```bash
uvx cookiecutter gh:getludic/template
```

**Note:** This template uses Ludic 1.6 or newer, which requires Python 3.14+ and uses t-strings. If you need to create a project with Ludic 0.5.x, use the 0.5 tag:

```bash
cookiecutter gh:getludic/template --checkout 0.5
```

Or with UV:

```bash
uvx cookiecutter gh:getludic/template --checkout 0.5
```
