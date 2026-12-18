# python-template

<div align="center">

**A composable Python project generator by [Tilt](https://github.com/tiltful).**

Start small. Select your tools. Grow deliberately.

</div>

---

## Generate a project

Install [uv](https://docs.astral.sh/uv/) and [Copier](https://copier.readthedocs.io/):

```sh
uv tool install copier
copier copy --trust gh:tiltful/python-template ./my-project
```

The questionnaire selects the project name, Python version, and optional integrations. Copier runs `uv lock` after rendering to create a reproducible lockfile. Review the template before granting permission to run its task.

To use a specific template release:

```sh
copier copy --trust --vcs-ref v0.1.0 gh:tiltful/python-template ./my-project
```

Update an existing project later with `copier update`.

```sh
cd my-project
uv sync --locked
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run ty check
```

## Optional integrations

| Option | What it adds |
| --- | --- |
| `cli` | Typer + Rich command-line application |
| `automation` | HTTPX helpers with bounded retry support |
| `telegram` | aiogram 3 bot skeleton with polling |
| `discord` | discord.py bot skeleton with an application command |
| `ai` | Provider-configurable Pydantic AI agent |
| `data` | Polars and DuckDB starter utilities |
| `browser` | Async Playwright browser helper |
| `ml` | PyTorch + Transformers starter utilities |

Every integration is opt-in. Features can be combined; disabled integrations do not leave their dependencies or source files in the generated project.

## Toolchain

- **uv** manages Python versions, environments, dependencies and the lockfile.
- **Ruff** handles linting and formatting.
- **ty** checks types.
- **pytest** runs tests.
- **Copier** renders projects and manages future template updates.

Python 3.12–3.15 can be selected. The default interpreter is Python 3.15; generated projects declare Python 3.12 as their minimum supported version.

## Design principles

- No web framework or backend stack by default.
- No database or external service unless explicitly selected.
- Prefer small, composable modules over framework-heavy abstractions.
- Keep secrets in environment variables; never commit real tokens or API keys.
- Test generated projects, not just template source.
- Use Gitmoji + Conventional Commits.

## Template development

The project questionnaire lives in `copier.yml`; generated files live in `template/`. Files ending in `.jinja` are rendered by Copier.

The template smoke-test workflow generates minimal, individual-feature and combined-feature projects, locks dependencies, installs supported profiles, and runs quality checks against generated output.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
