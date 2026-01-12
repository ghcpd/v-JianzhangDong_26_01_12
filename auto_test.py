"""auto_test.py

Detect environment (Windows/Linux/Docker) and run the appropriate test script.
Saves full output to logs/test_run.log with timestamp and a final status line: TEST PASSED or TEST FAILED
"""
from __future__ import annotations
import os
import sys
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")


def detect_environment() -> str:
    if os.path.exists("/.dockerenv") or os.environ.get("CI"):
        return "docker"
    if sys.platform.startswith("win"):
        return "windows"
    return "unix"


def run_script(cmd: list[str]) -> int:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout


def main() -> int:
    os.makedirs(LOG_DIR, exist_ok=True)
    env = detect_environment()
    if env == "windows":
        cmd = ["cmd", "/c", "run_test.bat"]
    else:
        cmd = ["/bin/sh", "-c", "./run_test.sh"]

    rc, out = run_script(cmd)
    ts = datetime.utcnow().isoformat() + "Z"
    status = "TEST PASSED" if rc == 0 else "TEST FAILED"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"== test run: {ts} ({env}) ==\n")
        f.write(out)
        f.write(f"\n{status}\n\n")
    print(out)
    print(status)
    return 0 if rc == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
