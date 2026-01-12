# Project overview

This repository contains a small example Python app and a set of developer
artifacts added to address technical debt and enable reproducible test runs.

Generated files
- `run_test.sh` — run tests on Linux / macOS / Docker (uses `python -m unittest`).
- `run_test.bat` — run tests on Windows.
- `setup.sh` — create a virtual environment and install dependencies from `requirements.txt`.
- `Dockerfile` — lightweight image that installs requirements and runs the test suite.
- `auto_test.py` — detects the environment, runs the appropriate test script, and appends logs to `logs/test_run.log`.
- `tests/test_app.py` — unit tests that verify the fixed behavior.
- `logs/test_run.log` — test run output (created when `auto_test.py` or test scripts run).
- `report.json` — structured report of the technical debt that was found and fixed.

Setup

1. Linux / macOS

    ./setup.sh
    . .venv/bin/activate

2. Windows (PowerShell)

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    if (Test-Path requirements.txt) { pip install -r requirements.txt }

Run tests

- Linux / macOS / Docker:

    ./run_test.sh

- Windows:

    run_test.bat

Automatic test runner

- `auto_test.py` detects Windows vs Linux/macOS/Docker and runs the correct test script.
- It writes a timestamped header, the full combined stdout/stderr, and a final
  `TEST PASSED` or `TEST FAILED` line to `logs/test_run.log`.

Examples

- Run the tests and inspect logs:

    python auto_test.py
    tail -n +1 logs/test_run.log

Notes

- This small codebase is intentionally simple. The fixes focused on:
  - consolidating storage behavior,
  - avoiding plaintext password storage (hashed with SHA-256 for demo),
  - improving input validation and error handling,
  - adding unit tests and reproducible test/run scripts.

If you want any additional checks (linting, CI pipeline, or packaging) I can add them.
