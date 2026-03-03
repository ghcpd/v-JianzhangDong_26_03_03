# Enterprise Feature Gateway

A FastAPI-based microservice that provides feature flag management with external service integration, CLI tooling, and token generation.

## Prerequisites

- **Python 3.14+**
- **pip** (comes with Python)
- **Docker** (optional, for containerised deployment)

## Quick Start

### 1. Set up the environment

**Linux / macOS:**

```bash
chmod +x setup.sh
./setup.sh
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure environment variables

The application requires an `admin_email` environment variable:

```bash
# Linux / macOS
export admin_email="admin@example.com"

# Windows PowerShell
$env:admin_email = "admin@example.com"
```

Alternatively, create a `.env` file in the project root:

```
admin_email=admin@example.com
```

### 3. Run the application

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`. Interactive docs are at `http://localhost:8000/docs`.

## API Endpoints

| Method | Path               | Description          |
|--------|--------------------|----------------------|
| GET    | `/api/v1/health`   | Health check         |
| GET    | `/api/v1/features` | List feature flags   |

## CLI Usage

```bash
# Show application configuration
python cli.py show-config

# Generate a SHA-256 token from a value
python cli.py generate-token <value>
```

## Running Tests

**Linux / macOS:**

```bash
chmod +x run_test.sh
./run_test.sh
```

**Windows:**

```cmd
run_test.bat
```

**Or directly with pytest:**

```bash
python -m pytest tests/ -v
```

Test results are logged to `logs/test_run.log`.

## Docker

Build and run with Docker:

```bash
docker build -t enterprise-feature-gateway .
docker run -e admin_email=admin@example.com -p 8000:8000 enterprise-feature-gateway
```

## Project Structure

```
├── app/
│   ├── api/            # Route handlers (health, features)
│   ├── clients/        # External HTTP client
│   ├── core/           # Config, dependencies, logging
│   ├── middleware/      # Request timing middleware
│   ├── models/         # Pydantic data models
│   └── services/       # Business logic (features, tokens)
├── tests/              # Test suite
├── conftest.py         # Python 3.14 / pydantic v2 compatibility shims
├── cli.py              # Typer CLI application
├── requirements.txt    # Pinned dependencies
├── requirements_backup.txt  # Original dependencies backup
├── report.json         # Dependency update changelog
├── Dockerfile          # Container build definition
├── setup.sh            # Environment setup (Linux/macOS)
├── run_test.sh         # Test runner (Linux/macOS)
├── run_test.bat        # Test runner (Windows)
└── .gitignore          # Git ignore rules
```

## Dependency Notes

This project was upgraded from legacy pydantic v1 dependencies to pydantic v2 for Python 3.14 compatibility. A `conftest.py` provides runtime shims so the application code works without modification. See `report.json` for the full list of changes and rationale.
