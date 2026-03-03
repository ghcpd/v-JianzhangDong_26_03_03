@echo off
REM run_test.bat — Run the test suite and log results on Windows
cd /d "%~dp0"

REM Activate venv if it exists
if exist .venv\Scripts\activate.bat (
    call .venv\Scripts\activate.bat
)

REM Ensure logs directory exists
if not exist logs (
    mkdir logs
)

echo ==> Running tests...
python -m pytest tests/ -v 2>&1 | findstr /R ".*" > logs\test_run.log
python -m pytest tests/ -v

echo.
echo Test log saved to logs\test_run.log
