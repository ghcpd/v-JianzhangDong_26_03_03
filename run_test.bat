@echo off
REM Run tests for the Enterprise Feature Gateway (Windows Batch)

REM Activate virtual environment
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo Virtual environment not found. Please run setup.sh or setup.bat first.
    exit /b 1
)

REM Create logs directory if it doesn't exist
if not exist "logs" mkdir logs

echo Running tests...
echo.

REM Run pytest with verbose output and tee to log file
python -m pytest tests/ -v > logs/test_run.log 2>&1

REM Show results
type logs\test_run.log

echo.
echo Test run complete. Results saved to logs\test_run.log

exit /b %ERRORLEVEL%
