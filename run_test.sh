#!/usr/bin/env bash
set -euo pipefail

# Create venv and run tests
PYVENV=.venv
if [ ! -d "$PYVENV" ]; then
  python3 -m venv "$PYVENV"
fi

source "$PYVENV/bin/activate"
python -m pip install --upgrade pip
pip install -r requirements.txt

# Run tests and preserve exit code
pytest -q
