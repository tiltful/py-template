# Contributing

Thanks for helping improve `python-template`.

Install uv and Copier with `uv tool install copier`, then clone the repository and create a feature branch.

## Template structure

- `copier.yml` contains prompts, defaults, feature exclusions and post-generation tasks.
- `template/` contains the generated project.
- `.github/workflows/template.yml` tests generated projects with optional integrations.

Template files ending in `.jinja` are rendered by Copier. Keep feature dependencies, source files, tests and README documentation in sync.

## Test a generated project

```sh
copier copy --trust --vcs-ref HEAD --defaults . /tmp/python-template-smoke
cd /tmp/python-template-smoke
mise install
task setup
task ci
```

Use a Copier data file to test specific feature combinations. The GitHub Actions template workflow exercises individual and combined integrations.

## Commit convention

Use **Gitmoji + Conventional Commits**:

```text
✨ feat: add optional Telegram integration
🐛 fix: handle empty package names
♻️ refactor: simplify template conditions
🧪 test: cover combined bot integrations
📝 docs: explain release workflow
```

Git-Cliff uses these prefixes to group changelog entries. Keep the parser in `cliff.toml` synchronized with this convention.

## Local tooling

The generated project pins uv, Task and Git-Cliff in `mise.toml`. Run `mise install` and `task setup` once. `task check` runs lint, formatting, type checking and tests; `task ci` also audits dependencies; `task release:check` additionally builds distributions. After `git init`, run `task hooks:install` to install the local pre-commit hooks.

Open a pull request against `main`. Do not merge until required checks pass and the change has been reviewed.
