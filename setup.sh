#!/usr/bin/env bash
# setup.sh — create a virtual environment and install requirements (Linux/macOS)
set -eu
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "setup complete: activate with '. .venv/bin/activate'"