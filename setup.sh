#!/usr/bin/env bash
set -e

# create virtual environment and install pinned dependencies
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Environment set up. Activate with 'source .venv/bin/activate'"