@echo off

REM Test script for Windows

echo Running tests...

REM Activate virtual environment if exists
if exist .venv (
    call .venv\Scripts\activate.bat
)

REM Run the unit tests
python -m unittest tests.py

REM Check exit code
if %errorlevel% equ 0 (
    echo Tests passed.
    exit /b 0
) else (
    echo Tests failed.
    exit /b 1
)