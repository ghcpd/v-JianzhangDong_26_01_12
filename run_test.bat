@echo off
if not exist logs mkdir logs
for /f "tokens=*" %%a in ('python -m pytest -q 2^>^&1') do @echo %%a >> logs\test_run.log
if %ERRORLEVEL% == 0 (
  echo %DATE% %TIME% TEST PASSED >> logs\test_run.log
) else (
  echo %DATE% %TIME% TEST FAILED (exit code %ERRORLEVEL%) >> logs\test_run.log
)
exit /b %ERRORLEVEL%
