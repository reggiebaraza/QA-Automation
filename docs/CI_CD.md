# CI/CD pipeline

This repository uses [GitHub Actions](https://docs.github.com/en/actions) to run the same checks a team would expect before merging: static analysis, installability, and tests with a coverage gate.

## Workflow file

- [`.github/workflows/ci.yml`](../.github/workflows/ci.yml)

## Triggers

| Event | When it runs |
|--------|----------------|
| `push` to `main` or `master` | After every push to the default branch |
| `pull_request` targeting `main` or `master` | On every PR update (including forks, subject to repo settings) |

## Concurrency

The workflow sets `concurrency` so that for a given branch, a newer run **cancels** an older in-flight run. That keeps feedback fast when pushing several commits in a row.

## Job matrix

Python **3.11** and **3.12** run in parallel on `ubuntu-latest`. That demonstrates compatibility testing across supported interpreters without doubling manual work.

## Stages (in order)

1. **Checkout** — clone the commit under test.
2. **Set up Python** — pins the matrix version and enables **pip caching** keyed on `pyproject.toml` for faster installs.
3. **Install** — editable install with dev extras: `pip install -e ".[dev]"` (pulls pytest, coverage, ruff, httpx).
4. **Ruff** — `ruff check src tests` for fast linting (style/import issues that often hide real bugs).
5. **Pytest + coverage** — `pytest --cov=portfolio_app` with `coverage.xml` for reporting. Project config (`pyproject.toml`) sets `fail_under = 85` so the job fails if coverage drops unexpectedly.
6. **Codecov (optional)** — uploads `coverage.xml` when on Python 3.12. The step uses `continue-on-error: true` so forks or repos without a Codecov token still get green CI. You can enable strict uploads later by adding a `CODECOV_TOKEN` secret and toggling `fail_ci_if_error`.

## What this is (and is not)

- **Is:** a realistic *continuous integration* loop for a Python service (lint + test + coverage gate + multi-version matrix).
- **Is not (yet):** continuous deployment. A natural next step would be a second workflow that builds a container image and deploys to a staging environment on `main`, gated by passing CI.

## Local parity

Run the same checks your laptop before opening a PR:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
ruff check src tests
pytest --cov=portfolio_app --cov-report=term-missing
```

Keeping local commands aligned with CI reduces “works on my machine” drift.
