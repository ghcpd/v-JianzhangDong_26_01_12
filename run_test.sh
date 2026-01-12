#!/usr/bin/env bash
set -e
mkdir -p logs
TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
{
  echo "Test run started: $TS"
  pytest -q
} 2>&1 | tee logs/test_run.log
RC=${PIPESTATUS[0]}
TS_END=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
if [ $RC -eq 0 ]; then
  echo "$TS_END TEST PASSED" | tee -a logs/test_run.log
else
  echo "$TS_END TEST FAILED (exit code $RC)" | tee -a logs/test_run.log
fi
exit $RC
