# Project: Technical Debt Fixes & Automation ✅

## Overview
This repository contains fixes for identified technical debt, automated tests, environment replication scripts, and an automatic test runner.

Files added/modified:
- `report.json` — structured list of all technical-debt issues found and proposed fixes.
- `app/` — core application code updated for security, typing, and testability (`user.py`, `post.py`, `storage.py`, `utils.py`, `main.py`).
- `tests/` — pytest test suite verifying behavior and preventing regressions.
- `requirements.txt` — updated to include `pytest`.
- `run_test.sh` — Linux/macOS script to run tests and write `logs/test_run.log`.
- `run_test.bat` — Windows script to run tests and write `logs\test_run.log`.
- `setup.sh` — helper to create a virtualenv and install requirements on Linux/macOS.
- `Dockerfile` — containerised environment for reproducing test runs.
- `auto_test.py` — automatic test runner that detects environment, runs tests, and writes timestamps and final status to `logs/test_run.log`.

---

## Setup (Linux/macOS)
1. Create and activate a virtual environment:
   - `bash setup.sh`
2. Run tests manually:
   - `bash run_test.sh`

## Setup (Windows)
1. Create a virtual environment:
   - `python -m venv .venv`
   - ` .\.venv\Scripts\activate`
2. Run tests manually:
   - `run_test.bat`

## Using Docker
1. Build the image:
   - `docker build -t oswe-mini-secondary .`
2. Run tests inside the container (automatically runs pytest):
   - `docker run --rm oswe-mini-secondary`

## Auto Test Runner
`auto_test.py` will detect the platform and run the appropriate test script (`run_test.sh` for Linux/macOS, `run_test.bat` for Windows). It logs all output to `logs/test_run.log` and appends a final line with timestamp: `TEST PASSED` or `TEST FAILED`.

Run it with:
- `python auto_test.py`

Logs:
- Output is available at `logs/test_run.log`. Look for the final line to determine pass/fail.

---

## Notes & Rationale 💡
- Passwords are now hashed using PBKDF2 with per-user salt to avoid storing plaintext credentials.
- Mutable global state was removed in favor of small store classes for better encapsulation and easier testing.
- Tests are added to ensure fixes are correct and to avoid regressions.

---

If you want, I can also open a PR with these changes or further split the changes into smaller commits with descriptive messages. 🔧
