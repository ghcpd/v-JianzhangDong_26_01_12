# Project

This repository contains a small example app and automated test infrastructure.

## Files generated/modified

- `app/` - application package
  - `__init__.py` - package init and logging setup
  - `main.py` - demo CLI (run with `python -m app.main --create-admin`)
  - `user.py` - secure user registration and authentication (password hashing)
  - `post.py` - post creation and listing (permission checks)
  - `storage.py` - thread-safe in-memory storage
  - `utils.py` - file helper utilities

- `tests/` - pytest tests covering users, posts, storage, and utils
- `requirements.txt` - runtime dependencies and `pytest` for testing
- `run_test.sh` - Linux/macOS script to install deps and run tests
- `run_test.bat` - Windows script to install deps and run tests
- `setup.sh` - setup script for Linux/macOS environments
- `Dockerfile` - container image that runs tests with `pytest`
- `auto_test.py` - automatic test runner that detects environment and logs to `logs/test_run.log`
- `logs/` - folder for test logs
- `report.json` - generated report of technical debt (created by developer)

## Setup

Linux/macOS:

1. `./setup.sh`
2. `source .venv/bin/activate`
3. `./run_test.sh`

Windows (PowerShell / CMD):

1. `python -m venv .venv`
2. `.\.venv\Scripts\activate`
3. `run_test.bat`

Docker:

1. `docker build -t repo-test .`
2. `docker run --rm repo-test`

## Running auto-test

`auto_test.py` detects the environment (Windows/Linux/Docker) and runs the appropriate test script,
writing all output into `logs/test_run.log` and appending a final `TEST PASSED` or `TEST FAILED` line.

Usage:

```
python auto_test.py
```

The log contains timestamps and the final status line.

## Logs

Open `logs/test_run.log` to review the full output. Look for the final status line: `TEST PASSED` or `TEST FAILED`.
