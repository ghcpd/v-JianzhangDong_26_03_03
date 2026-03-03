#!/usr/bin/env bash
# run_test.sh — Run the test suite and log results
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Activate venv if it exists
if [ -f .venv/bin/activate ]; then
    # shellcheck disable=SC1091
    source .venv/bin/activate
fi

# Ensure logs directory exists
mkdir -p logs

echo "==> Running tests..."
python -m pytest tests/ -v 2>&1 | tee logs/test_run.log

echo ""
echo "Test log saved to logs/test_run.log"
