# oswe-mini-m23a1s255-new — environment & technical-debt fixes

## What I changed / added ✅
- Fixed multiple technical-debt issues in `app/` (secure password storage, consistent storage schema, input validation, thread-safety, safer file I/O).
- Added a structured `report.json` describing each issue and the fix.
- Added unit tests (`tests/`) that verify behavior and prevent regressions.
- Added cross-platform test automation and environment scripts:
  - `run_test.sh` (Linux/macOS)
  - `run_test.bat` (Windows)
  - `auto_test.py` — detects environment and runs the appropriate test script, writing `logs/test_run.log` with timestamp and final status.
- Added developer convenience files: `setup.sh`, `Dockerfile`, `pytest.ini`, and updated `requirements.txt`.

## Files generated and their purpose 🔧
- `report.json` — structured technical-debt report (summary + per-file details).
- `tests/` — pytest unit tests covering user/post/storage/utils and the auto-tester.
- `auto_test.py` — automatic test executor and logger (cross-platform).
- `run_test.sh` / `run_test.bat` — platform-specific test runners.
- `setup.sh` — create virtualenv and install dependencies (Linux/macOS).
- `Dockerfile` — reproduce environment and run tests in Docker.
- `logs/test_run.log` — test execution log (created at runtime).

## Quick start — Linux / macOS
1. Create virtualenv and install deps:

   ./setup.sh

2. Run tests:

   ./run_test.sh

3. Or run the automatic tester (detects environment and logs results):

   python auto_test.py

4. Check results:

   tail -n +1 logs/test_run.log
   Look for a final line containing `TEST PASSED` or `TEST FAILED`.

## Quick start — Windows (PowerShell)
1. Install dependencies in your preferred environment (or use the included `Dockerfile`).
2. Run tests:

   .\run_test.bat

3. Or run `auto_test.py` with the system Python:

   python auto_test.py

4. Check `logs\test_run.log` for the timestamped results.

## How `auto_test.py` determines success
- It runs the platform-specific test script and returns the same exit code.
- The log (`logs/test_run.log`) always contains a timestamp and a final status line: `TEST PASSED` or `TEST FAILED`.

## Reproducing with Docker

  docker build -t oswe-mini-test .
  docker run --rm oswe-mini-test

## Development notes / rationale (short)
- Passwords are now stored as salted PBKDF2 hashes (no plaintext).
- Module-level globals are protected by locks and accessors to make unit tests reliable.
- I/O is explicit about encoding and uses atomic writes to avoid corruption.
- Tests exercise happy and sad paths and will catch regressions.

If you want, I can open a PR with these changes, or split the work into smaller commits for review. ✨
