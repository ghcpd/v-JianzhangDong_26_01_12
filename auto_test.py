#!/usr/bin/env python3
"""Auto test runner: detect environment, run tests, and log results."""
from __future__ import annotations

import os
import platform
import shlex
import subprocess
from datetime import datetime
from pathlib import Path

LOG_PATH = Path("logs")
LOG_PATH.mkdir(exist_ok=True)
LOG_FILE = LOG_PATH / "test_run.log"


def _is_docker() -> bool:
    # Common heuristic: /.dockerenv file or 'docker' in cgroup
    if Path("/.dockerenv").exists():
        return True
    try:
        with open("/proc/1/cgroup", "r") as f:
            content = f.read()
            if "docker" in content or "kubepods" in content:
                return True
    except Exception:
        pass
    return False


def _choose_script() -> tuple[str, list[str]]:
    system = platform.system()
    if _is_docker():
        return ("docker", ["pytest", "-q"])  # run directly inside container
    if system == "Windows":
        return ("windows", ["cmd", "/c", "run_test.bat"]) 
    return ("unix", ["bash", "run_test.sh"])


def main() -> int:
    env, cmd = _choose_script()
    timestamp = datetime.utcnow().isoformat() + "Z"

    with open(LOG_FILE, "a", encoding="utf-8") as out:
        out.write(f"[{timestamp}] Running tests (env={env}) cmd={shlex.join(cmd)}\n")
        try:
            proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            out.write(proc.stdout)
            if proc.returncode == 0:
                out.write(f"[{timestamp}] TEST PASSED\n")
                return 0
            else:
                out.write(f"[{timestamp}] TEST FAILED (exit_code={proc.returncode})\n")
                return proc.returncode
        except Exception as e:
            out.write(f"[{timestamp}] TEST FAILED (exception: {e})\n")
            return 2


if __name__ == "__main__":
    raise SystemExit(main())