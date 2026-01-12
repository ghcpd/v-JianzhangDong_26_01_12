"""Automatic test runner that detects the environment and runs the appropriate test script.

Behavior:
- By default runs platform-specific test script (run_test.sh on POSIX, run_test.bat on Windows).
- Environment variable `AUTO_TEST_CMD` may be set to override the command (used by tests).
- Environment variable `LOG_PATH` may be set to change the log file location.
- Writes timestamped output and a final status line (TEST PASSED / TEST FAILED) to the log.
- Exit code mirrors the underlying test script's exit code (0 == success).
"""
from __future__ import annotations

import os
import platform
import subprocess
import sys
from datetime import datetime


def _detect_command() -> str:
    # Allow overriding for testing or advanced uses
    override = os.environ.get("AUTO_TEST_CMD")
    if override:
        return override

    system = platform.system()
    if system == "Windows":
        return str(os.path.join(os.getcwd(), "run_test.bat"))
    # assume POSIX for Linux / Darwin
    return str(os.path.join(os.getcwd(), "run_test.sh"))


def _log_path() -> str:
    return os.environ.get("LOG_PATH", os.path.join(os.getcwd(), "logs", "test_run.log"))


def _timestamp() -> str:
    return datetime.utcnow().isoformat() + "Z"


def main() -> int:
    cmd = _detect_command()
    logpath = _log_path()
    os.makedirs(os.path.dirname(logpath), exist_ok=True)

    with open(logpath, "a", encoding="utf-8") as logf:
        header = f"[{_timestamp()}] Running: {cmd}\n"
        logf.write(header)
        logf.flush()

        # Run the command. Use shell for convenience when a single string is provided.
        try:
            res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            logf.write(res.stdout or "")
            status = "TEST PASSED" if res.returncode == 0 else "TEST FAILED"
        except Exception as exc:
            logf.write(f"Exception while running tests: {exc}\n")
            status = "TEST FAILED"
            res = None

        footer = f"[{_timestamp()}] {status}\n"
        logf.write(footer)
        logf.flush()

    # Mirror the subprocess exit code when possible
    return (res.returncode if res is not None else 1)


if __name__ == "__main__":
    code = main()
    sys.exit(code)
