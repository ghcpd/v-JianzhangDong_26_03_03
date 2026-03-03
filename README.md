# Enterprise Feature Gateway

A FastAPI-based REST service for managing enterprise features with secure dependency management.

## 📋 Table of Contents

- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Running the Application](#running-the-application)
- [Docker](#docker)
- [Project Structure](#project-structure)
- [Security Updates](#security-updates)
- [Troubleshooting](#troubleshooting)

## Requirements

- **Python 3.11 or 3.12** (Python 3.14+ has annotation handling changes incompatible with pydantic 1.10.x)
- pip (Python package manager)
- Virtual environment support (venv)

> **Note**: This project was designed for Python 3.10-3.12. Python 3.14 introduced breaking changes in annotation evaluation that are incompatible with pydantic 1.10.x.

## Installation

### Automatic Setup (Recommended)

**On Linux/macOS:**
```bash
chmod +x setup.sh
./setup.sh
```

**On Windows (using Git Bash or WSL):**
```bash
bash setup.sh
```

**On Windows (PowerShell/Command Prompt):**
```cmd
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
mkdir logs
```

### Manual Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

2. Activate the virtual environment:
   - Linux/macOS: 
     ```bash
     source .venv/bin/activate
     ```
   - Windows CMD:
     ```cmd
     .\.venv\Scripts\activate.bat
     ```
   - Windows PowerShell:
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create logs directory:
   ```bash
   mkdir logs
   ```

## Configuration

Set the following environment variables before running:

- `ADMIN_EMAIL`: Administrator email address (required by tests)
  ```bash
  export ADMIN_EMAIL="admin@example.com"  # Linux/macOS
  set ADMIN_EMAIL=admin@example.com       # Windows CMD
  ```

## Running Tests

### Using provided scripts

**Linux/macOS:**
```bash
chmod +x run_test.sh
./run_test.sh
```

**Windows:**
```cmd
run_test.bat
```

### Direct pytest

```bash
python -m pytest tests/ -v
```

### Test options

```bash
# Run specific test file
python -m pytest tests/test_enterprise.py -v

# Run with coverage
python -m pytest tests/ --cov=app --cov-report=html

# Run in parallel
python -m pytest tests/ -n auto
```

Test results are saved to `logs/test_run.log`.

## Running the Application

### Development server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### CLI Commands

```bash
# Show configuration
python cli.py show-config

# Generate token
python cli.py generate-token "my-value"
```

## Docker

### Build image

```bash
docker build -t enterprise-feature-gateway .
```

### Run tests in container

```bash
docker run --rm enterprise-feature-gateway
```

### Run API server in container

```bash
docker run -p 8000:8000 enterprise-feature-gateway \
    python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### With environment variables

```bash
docker run -p 8000:8000 -e ADMIN_EMAIL="admin@example.com" enterprise-feature-gateway
```

## Project Structure

```
.
├── app/                           # Main application package
│   ├── __init__.py
│   ├── main.py                   # FastAPI application factory
│   ├── api/                      # API endpoints
│   │   ├── __init__.py
│   │   ├── health.py             # Health check endpoints
│   │   └── features.py           # Feature endpoints
│   ├── clients/                  # External service clients
│   │   └── external_client.py
│   ├── core/                     # Core functionality
│   │   ├── config.py             # Configuration and settings
│   │   ├── dependencies.py       # Dependency injection
│   │   └── logging.py            # Logging setup
│   ├── middleware/               # FastAPI middleware
│   │   └── request_timer.py      # Request timing middleware
│   ├── models/                   # Pydantic models
│   │   └── feature_models.py
│   └── services/                 # Business logic
│       ├── feature_service.py
│       └── token_service.py
├── cli.py                        # CLI interface
├── tests/                        # Test suite
│   └── test_enterprise.py        # Enterprise tests
├── requirements.txt              # Python dependencies
├── requirements_backup.txt       # Backup of original dependencies
├── Dockerfile                    # Docker configuration
├── setup.sh                      # Setup script (Unix)
├── run_test.sh                   # Test runner script (Unix)
├── run_test.bat                  # Test runner script (Windows)
├── README.md                     # This file
├── .gitignore                    # Git ignore patterns
└── logs/                         # Test and application logs
    └── test_run.log              # Latest test results

```

## Security Updates

### Dependency Updates Summary

All dependencies have been updated to secure, verified versions. See `report.json` for detailed changelog.

**Updated Packages:**
- `fastapi`: 0.95.0 → 0.100.0
- `pydantic`: 1.10.13 → 1.10.15
- `httpx`: 0.24.0 → 0.25.1
- `typer`: 0.7.0 → 0.9.0
- `click`: 8.0.4 → 8.1.7
- `uvicorn`: 0.22.0 → 0.24.0
- `pytest`: 7.4.0 → 7.4.3
- **New:** `email-validator`: 2.2.0

All packages are now **pinned to specific versions** for reproducible builds and deterministic dependencies.

### Security Notes

- No vulnerable dependencies
- All packages updated to latest stable versions available
- Email validation properly configured with email-validator
- HTTPS ready for production deployment

## Troubleshooting

### ImportError: No module named 'X'

Make sure you have activated the virtual environment and installed dependencies:
```bash
source .venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
```

### Python 3.14 Compatibility

If using Python 3.14, you may encounter pydantic annotation evaluation errors. This is due to Python 3.14's breaking changes in type annotation handling. **Solution**: Use Python 3.11 or 3.12 instead.

To check your Python version:
```bash
python --version
```

### Port 8000 already in use

Use a different port:
```bash
uvicorn app.main:app --reload --port 8001
```

### Tests failing with permission denied

Ensure test runner scripts are executable:
```bash
chmod +x run_test.sh
```

### Virtual environment not found

Recreate the virtual environment:
```bash
rm -rf .venv
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Development

### Code style

```bash
# Format with black
black app/ tests/ cli.py

# Lint with flake8
flake8 app/ tests/ cli.py

# Type checking with mypy
mypy app/
```

### Contributing

1. Create a feature branch
2. Make your changes
3. Run tests: `python -m pytest tests/ -v`
4. Commit with clear messages

## License

Enterprise Feature Gateway - All rights reserved
