# QA Automation Portfolio

This repo is a **small sample backend** plus **automated tests** and a **GitHub Actions pipeline**. It is meant to show how you approach quality: tests that match how the app is built, and CI that runs the same checks on every change.

[![CI](https://github.com/reggiebaraza/QA-Automation/actions/workflows/ci.yml/badge.svg)](https://github.com/reggiebaraza/QA-Automation/actions/workflows/ci.yml)

If the green “CI” badge above is broken, your project URL may differ from `reggiebaraza/QA-Automation`. Fix the link in this file to match your GitHub **owner** and **repo name**.

---

## What you will find here (in plain English)

| Topic | What it means here |
|--------|---------------------|
| **Sample app** | A tiny REST API (FastAPI) that calculates a checkout discount from customer tier and date. |
| **Unit tests** | Tests that call the **discount rules only** — no web server. They run in milliseconds. |
| **API tests** | Tests that call the **real HTTP routes** in-process (still fast, no browser). |
| **Coverage** | Tests must keep the main code well covered; the project fails CI if coverage drops below **85%**. |
| **Linting** | **Ruff** runs in CI to catch common Python mistakes before tests run. |
| **CI** | Every push and pull request runs lint + tests on **Python 3.11 and 3.12**. Details: [`docs/CI_CD.md`](docs/CI_CD.md). |
| **Who can merge to `main`** | GitHub settings (not this README). Step-by-step: [`docs/REPO_ACCESS_AND_MAIN.md`](docs/REPO_ACCESS_AND_MAIN.md). Default code owner: [`CODEOWNERS`](.github/CODEOWNERS). |

---

## How the code is organized

Think of two layers:

1. **`discount_service.py`** — the rules (math and logic only). Easy to test without HTTP.
2. **`main.py`** — the web layer (URLs, JSON, status codes). It calls the service.

```
Browser / curl  →  FastAPI (main.py)  →  discount rules (discount_service.py)
```

---

## Run the project on your machine

You need **Python 3.11 or newer**.

**1. Create a virtual environment and install**

```bash
python -m venv .venv
source .venv/bin/activate
# On Windows:  .venv\Scripts\activate

pip install -e ".[dev]"
```

**2. Start the API**

```bash
uvicorn portfolio_app.main:app --reload --app-dir src
```

Then open:

- [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) — interactive API docs  
- [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) — simple health check  

**3. Run the same checks CI runs**

```bash
ruff check src tests
pytest --cov=portfolio_app --cov-report=term-missing
```

**Optional:** run only unit tests or only API tests:

```bash
pytest -m unit
pytest -m api
```

---

## Folder map

| Path | Role |
|------|------|
| `src/portfolio_app/` | The app (service + API). |
| `tests/` | All pytest tests and shared fixtures. |
| `.github/workflows/ci.yml` | What GitHub runs automatically. |
| `docs/CI_CD.md` | Explains the pipeline line by line. |
| `docs/REPO_ACCESS_AND_MAIN.md` | How to require PRs to `main` and use code owners. |
| `pyproject.toml` | Libraries, test options, coverage floor, Ruff settings. |

---

## Ideas if you extend this portfolio later

Examples: contract tests from the OpenAPI schema, browser tests (e.g. Playwright), a workflow that builds a Docker image, or load tests on a schedule.

---

## License

Add a `LICENSE` file when you want to spell out how others may reuse this code.
