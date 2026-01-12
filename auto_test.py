#!/usr/bin/env python3
"""Auto-run tests and save a timestamped log.

This script detects the current environment (Windows / Linux / Docker) and
executes the appropriate test script. All output is captured and written to
logs/test_run.log with a final status line: TEST PASSED or TEST FAILED.
"""
import os
import platform
import subprocess
from datetime import datetime

LOG_PATH = os.path.join("logs", "test_run.log")


def _is_docker() -> bool:
    # Common heuristic: /.dockerenv file exists in many containers
    return os.path.exists("/.dockerenv") or os.environ.get("IS_DOCKER") == "1"


def main() -> int:
    system = platform.system()
    if system == "Windows":
        cmd = ["cmd", "/c", "run_test.bat"]
    else:
        # treat Linux/macOS and Docker similarly
        cmd = ["/bin/bash", "run_test.sh"]

    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    started_at = datetime.utcnow().isoformat() + "Z"

    with open(LOG_PATH, "a", encoding="utf-8") as logf:
        logf.write(f"--- Test run at {started_at} ({system}) ---\n")
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        output = proc.stdout.decode("utf-8", errors="replace")
        logf.write(output)

        if proc.returncode == 0:
            logf.write("TEST PASSED\n")
            print("TEST PASSED")
            return 0
        else:
            logf.write("TEST FAILED\n")
            print("TEST FAILED")
            return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
