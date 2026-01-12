@echo off
REM Create venv if missing
if not exist .venv\Scripts\python.exe (
    python -m venv .venv
)
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt

REM Run pytest and forward exit code
.venv\Scripts\pytest -q
exit /b %ERRORLEVEL%