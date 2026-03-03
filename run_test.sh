#!/bin/bash
# Run tests for the Enterprise Feature Gateway

set -e

# Activate virtual environment
if [[ -f ".venv/bin/activate" ]]; then
    source .venv/bin/activate
elif [[ -f ".venv/Scripts/activate" ]]; then
    source .venv/Scripts/activate
else
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Create logs directory if it doesn't exist
mkdir -p logs

echo "Running tests..."
echo ""

# Run pytest with verbose output and tee to log file
python -m pytest tests/ -v | tee logs/test_run.log

# Capture exit code
TEST_EXIT_CODE=${PIPESTATUS[0]}

echo ""
echo "Test run complete. Results saved to logs/test_run.log"

exit $TEST_EXIT_CODE
