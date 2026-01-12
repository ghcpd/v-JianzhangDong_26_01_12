# Project — improved sample app and test tooling

This repository contains a small example Python package (`app/`) plus tests and automation that address several technical-debt items.

Generated files
- `report.json` — structured list of identified technical-debt issues and the changes applied.
- `requirements.txt` — project dependencies (added `pytest`).
- `Dockerfile` — container image that installs dependencies and runs `auto_test.py`.
- `setup.sh` — convenience script to create a virtualenv and install dependencies (Linux/macOS).
- `run_test.sh` — runs the pytest suite (Linux/macOS).
- `run_test.bat` — runs the pytest suite (Windows).
- `auto_test.py` — detects the environment, runs the appropriate test script, and writes logs to `logs/test_run.log`.
- `tests/` — unit and small integration tests validating fixes.

Setup

Linux / macOS

1. Create and activate a virtual environment:
   ```bash
   bash setup.sh
   . .venv/bin/activate
   ```
2. Run tests:
   ```bash
   bash run_test.sh
   ```

Windows (PowerShell)

1. Install requirements into your environment:
   ```powershell
   python -m pip install -r requirements.txt
   ```
2. Run tests:
   ```powershell
   .\run_test.bat
   ```

Docker

1. Build the image:
   ```bash
   docker build -t sample-app .
   ```
2. Run the container (it will execute `auto_test.py`):
   ```bash
   docker run --rm sample-app
   ```

Using `auto_test.py`

- `auto_test.py` detects the environment (`windows`, `unix`, or `docker`) and runs the corresponding test script.
- It appends a run record to `logs/test_run.log` including a UTC timestamp, captured stdout/stderr, and a final status line: either `TEST PASSED` or `TEST FAILED`.

Checking logs

Open `logs/test_run.log` to see recent runs. Look for the last `TEST PASSED` / `TEST FAILED` line to determine the final status.

Notes

- The code changes remove module-level mutable state, add basic password hashing, replace magic strings with exceptions, and add tests.
- The changes are meant for demonstration and unit testing only; do not treat the simple hashing as production-grade password storage.