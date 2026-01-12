@echo off
REM run_test.bat — Windows test runner (cmd)
python -m pytest -q
EXIT /B %ERRORLEVEL%
