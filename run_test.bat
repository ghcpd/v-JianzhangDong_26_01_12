@echo off
python -m unittest discover -v tests
if %ERRORLEVEL% NEQ 0 (
  exit /b %ERRORLEVEL%
)
