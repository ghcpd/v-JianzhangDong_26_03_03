#!/bin/bash
# Setup script for setting up development environment
# Cross-platform compatible for Unix-like systems (Linux, macOS, Git Bash)

set -e

echo "Setting up Enterprise Feature Gateway..."
echo ""

# Detect Python version
echo "1. Checking Python version..."
PYTHON_VERSION=$(python --version 2>&1 | grep -oP 'Python \K\d+\.\d+' | head -1)
echo "   Found Python $PYTHON_VERSION"

if [[ "$PYTHON_VERSION" == "3.14"* ]]; then
    echo "   ⚠️  WARNING: Python 3.14 has type annotation changes incompatible with pydantic 1.10.x"
    echo "   Please use Python 3.11 or 3.12 instead for this project"
fi

# Create virtual environment
echo ""
echo "2. Creating virtual environment..."
if [ ! -d ".venv" ]; then
    python -m venv .venv
    echo "   ✓ Virtual environment created"
else
    echo "   ✓ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "3. Activating virtual environment..."
if [[ -f ".venv/bin/activate" ]]; then
    source .venv/bin/activate
    echo "   ✓ Virtual environment activated"
elif [[ -f ".venv/Scripts/activate" ]]; then
    source .venv/Scripts/activate
    echo "   ✓ Virtual environment activated (Windows bash)"
else
    echo "   ✗ Could not find activation script"
    exit 1
fi

# Upgrade pip, setuptools, wheel
echo ""
echo "4. Upgrading pip, setuptools, wheel..."
python -m pip install --upgrade pip setuptools wheel --quiet
echo "   ✓ Updated Python tools"

# Install dependencies
echo ""
echo "5. Installing dependencies from requirements.txt..."
pip install -r requirements.txt --quiet
echo "   ✓ Dependencies installed"

# Create logs directory
echo ""
echo "6. Creating logs directory..."
mkdir -p logs
echo "   ✓ Logs directory ready"

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  - Activate environment: source .venv/bin/activate (Linux/macOS) or .venv\\Scripts\\activate (Windows)"
echo "  - Run tests: pytest tests/ -v"
echo "  - Run app: uvicorn app.main:app --reload"
echo ""
