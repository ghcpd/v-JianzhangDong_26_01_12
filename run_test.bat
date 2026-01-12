@echo off
REM Run tests on Windows and append status to logs\test_run.log
if not exist logs mkdir logs
set PYTHONPATH=%PYTHONPATH%;.
python -m pytest -q %*
if %ERRORLEVEL%==0 (
  for /f "tokens=1-6 delims=/:. " %%a in ('echo %date% %time%') do set TS=%%a-%%b-%%c_%%d:%%e:%%f
  echo [%TS%] TEST PASSED >> logs\test_run.log
  exit /b 0
) else (
  for /f "tokens=1-6 delims=/:. " %%a in ('echo %date% %time%') do set TS=%%a-%%b-%%c_%%d:%%e:%%f
  echo [%TS%] TEST FAILED >> logs\test_run.log
  exit /b %ERRORLEVEL%
)
