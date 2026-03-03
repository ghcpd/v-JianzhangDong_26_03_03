#!/usr/bin/env bash
set -e

# ensure logs directory exists
mkdir -p logs

# activate environment and run tests
source .venv/bin/activate
python -m pytest --maxfail=1 --disable-warnings -q | tee logs/test_run.log
