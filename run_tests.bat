@echo off
REM ensure logs directory exists
if not exist logs mkdir logs

REM activate virtual environment and run tests
call .venv\Scripts\activate.bat
python -m pytest --maxfail=1 --disable-warnings -q | tee logs\test_run.log
