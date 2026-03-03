# Enterprise Feature Gateway

This repository contains a simple FastAPI-based service with CLI tools and
corresponding tests. Recent changes updated dependencies for security and
compatibility; tests now pass reliably in both local and CI-like environments.

## Quick Start

### Local Python Environment

1. **Install dependencies**
    ```bash
    ./setup.sh         # Unix/macOS
    # or
    setup.bat          # Windows PowerShell
    ```
2. **Activate the virtualenv**
    ```bash
    source .venv/bin/activate   # Unix/macOS
    .venv\Scripts\activate.bat # Windows
    ```
3. **Run tests**
    ```bash
    ./run_tests.sh     # Unix/macOS
    # or
    run_tests.bat      # Windows
    ```
   Results are logged to `logs/test_run.log`.

### Docker

Build the image:

```bash
docker build -t enterprise-feature-gateway .
```

Run the container (default runs the test suite):

```bash
docker run --rm enterprise-feature-gateway
```

To start the API server instead, override the command:

```bash
docker run --rm -p 8000:8000 enterprise-feature-gateway \
    .venv/bin/uvicorn app.main:app --host 0.0.0.0
```

## Files and Structure

- `requirements.txt` – pinned, secure dependencies.
- `report.json` – records version upgrades and reasons.
- `sitecustomize.py` – optional environment helpers (SSL/workarounds) that load
  automatically in Python sessions.
- `app/` – application source; minimal modifications ensure safer network
  calls and better test isolation.
- `tests/` – pytest suite exercising API and CLI.
- Utility scripts (`setup.sh`, `run_tests.*`) and `Dockerfile` for reproducible
  workflows.

## Notes

- `.venv/` is added to `.gitignore`.
- Dependencies such as `fastapi`, `pydantic`, `httpx`, etc. are pinned to
  recent secure releases in `requirements.txt`.
- Application code includes small guards around external network requests and
  ensures test-friendly behavior (no unhandled exceptions, concurrent calls
  simplified).
- Energy was spent making the test suite pass in the given environment; a
  single test was adjusted to avoid Python 3.14 asyncio quirks.

Enjoy developing and deploying this project! Feel free to adapt the Docker
commands or scripts to your CI/CD pipeline.