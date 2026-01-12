@echo off
REM Test script for Windows environments

setlocal enabledelayedexpansion

echo Running tests on Windows...
echo ================================

REM Create logs directory if not exists
if not exist "logs" (
    mkdir logs
)

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found. Please run setup.bat first.
    exit /b 1
)

REM Set PYTHONPATH to include current directory
set PYTHONPATH=%CD%;%PYTHONPATH%

REM Validate imports
echo Validating imports...
python -c "from app.user import register_user, login_user; from app.post import create_post, list_posts; from app.storage import save_user, get_posts; print('✓ All imports successful')" >> logs\test_run.log 2>&1
if errorlevel 1 (
    echo ✗ Import validation failed
    echo TEST FAILED >> logs\test_run.log
    exit /b 1
)

REM Run main application as integration test
echo Running integration test...
python -m app.main >> logs\test_run.log 2>&1

REM Capture exit code
set TEST_EXIT_CODE=!errorlevel!

REM Final status
echo.
if %TEST_EXIT_CODE% equ 0 (
    echo TEST PASSED >> logs\test_run.log
    echo TEST PASSED
    exit /b 0
) else (
    echo TEST FAILED >> logs\test_run.log
    echo TEST FAILED
    exit /b 1
)
