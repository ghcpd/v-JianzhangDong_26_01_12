#!/usr/bin/env bash
set -euo pipefail

# ensure tests run from repository root
PYTHONPATH="${PYTHONPATH:-.}"
export PYTHONPATH
mkdir -p logs
pytest -q "$@"
EXIT_CODE=$?
TS=$(python -c "from datetime import datetime; print(datetime.utcnow().isoformat()+'Z')")
if [ $EXIT_CODE -eq 0 ]; then
  echo "[$TS] TEST PASSED" >> logs/test_run.log
else
  echo "[$TS] TEST FAILED" >> logs/test_run.log
fi
exit $EXIT_CODE
