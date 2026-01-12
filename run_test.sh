#!/usr/bin/env bash
# run_test.sh — run test suite on Linux / macOS
set -euo pipefail
python -m pytest -q
