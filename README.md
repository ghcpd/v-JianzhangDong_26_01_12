# oswe-mini-m23a1s255-new — reproducible demo + tests

Overview
- report.json — automated technical-debt audit (this run).
- app/ — application source (refactored to remove key technical debt).
- tests/ — pytest test-suite that verifies fixes and provides regression coverage.
- run_test.sh / run_test.bat — platform-specific test runners.
- setup.sh — create venv and install dependencies (Linux/macOS).
- Dockerfile — image that installs deps and runs the test-suite.
- auto_test.py — detect environment, run tests, and append logs to `logs/test_run.log`.
- logs/test_run.log — append-only test run history (created when you run `auto_test.py`).

Quick start (Linux / macOS)

1. Create environment and install deps:
   ./setup.sh

2. Run tests:
   ./run_test.sh

3. Use auto-test runner (detects environment and writes logs):
   python auto_test.py

Quick start (Windows — PowerShell / cmd)

1. Install dependencies into your preferred environment (venv recommended):
   py -3 -m venv .venv; .venv\Scripts\pip.exe install -r requirements.txt

2. Run tests:
   run_test.bat

3. Use auto-test runner (Windows):
   py -3 auto_test.py

Docker

Build and run the test image:

  docker build -t repo-test .
  docker run --rm repo-test

Where to look for results
- Test output is printed to the console by the platform scripts.
- `logs/test_run.log` contains timestamped runs and a final status line: `TEST PASSED` or `TEST FAILED`.

Technical notes
- Passwords are stored as PBKDF2-HMAC-SHA256 salted hashes (no third-party libs).
- Public API functions have type hints and docstrings; global mutable state exposure has been minimised.

If you'd like, I can:
- Open a PR with these changes
- Add CI config (GitHub Actions)
- Harden the API (tokens, persistent storage)
