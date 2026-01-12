@echo off
REM run_test.bat — run the pytest suite on Windows
python -m pytest -q
EXIT /B %ERRORLEVEL%