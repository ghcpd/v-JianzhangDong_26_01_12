#!/usr/bin/env bash
# setup.sh — create a venv and install requirements
set -euo pipefail
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
echo "Setup complete. To activate: source .venv/bin/activate"