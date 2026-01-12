"""auto_test.py — detect environment, run tests, and write logs.

The script chooses the appropriate test runner (run_test.sh or run_test.bat) and
records stdout/stderr plus a timestamp and final status line to logs/test_run.log.
"""
import os
import platform
import subprocess
from datetime import datetime

LOG_PATH = os.path.join("logs", "test_run.log")


def detect_environment() -> str:
    system = platform.system()
    if system == "Windows":
        return "windows"
    # simple Docker detection on Linux
    if os.path.exists("/.dockerenv"):
        return "docker"
    try:
        with open("/proc/1/cgroup", "r") as f:
            text = f.read()
            if "docker" in text or "kubepods" in text:
                return "docker"
    except Exception:
        pass
    if system == "Linux" or system == "Darwin":
        return "unix"
    return "unknown"


def run_script_for_env(env: str) -> int:
    if env == "windows":
        cmd = ["cmd.exe", "/c", "run_test.bat"]
    else:
        cmd = ["bash", "run_test.sh"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write("\n---\n")
        fh.write(f"Timestamp: {datetime.utcnow().isoformat()}Z\n")
        fh.write(f"Environment: {env}\n")
        fh.write(f"Command: {' '.join(cmd)}\n")
        fh.write("--- STDOUT ---\n")
        fh.write(proc.stdout or "")
        fh.write("\n--- STDERR ---\n")
        fh.write(proc.stderr or "")
        if proc.returncode == 0:
            fh.write("\nTEST PASSED\n")
        else:
            fh.write("\nTEST FAILED\n")
    return proc.returncode


def main() -> int:
    os.makedirs("logs", exist_ok=True)
    env = detect_environment()
    exit_code = run_script_for_env(env)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())