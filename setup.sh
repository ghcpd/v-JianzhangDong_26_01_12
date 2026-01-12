#!/usr/bin/env bash
set -e
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Setup complete. Activate the virtualenv: source .venv/bin/activate"