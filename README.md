# Project Documentation

## Overview

This project is a simple user and post management system. It includes fixes for various technical debt issues identified in the codebase.

### Generated Files and Their Purpose

- `report.json`: JSON file containing a structured report of all identified technical debt issues, their severity, and the fixes applied.
- `Dockerfile`: Docker configuration for containerizing the application.
- `setup.sh`: Shell script for setting up the environment on Linux/macOS.
- `run_test.sh`: Shell script to run tests on Linux/macOS.
- `run_test.bat`: Batch script to run tests on Windows.
- `auto_test.py`: Python script that automatically detects the environment and runs the appropriate test script, logging results to `logs/test_run.log`.

## Setup Instructions

### General Setup

1. Ensure Python 3.14 or higher is installed.
2. Clone or navigate to the project directory.

### Windows Setup

1. Run `auto_test.py` or manually:
   - Create a virtual environment: `python -m venv .venv`
   - Activate: `.venv\Scripts\activate`
   - Install dependencies: `pip install -r requirements.txt`

### Linux/macOS Setup

1. Run `./setup.sh` to set up the virtual environment and install dependencies.
2. Alternatively, run `auto_test.py`.

### Docker Setup

1. Build the Docker image: `docker build -t myapp .`
2. Run the container: `docker run myapp`

## Running the Application

- To run the main application: `python -m app.main`
- The application registers 10 users, logs them in, creates a post, and lists posts.

## Running Tests

### Automatic Testing

Run `python auto_test.py` to automatically detect the environment and execute the appropriate test script. This will:
- Detect if running on Windows or Linux/macOS.
- Run `run_test.bat` on Windows or `run_test.sh` on Linux/macOS.
- Log all output to `logs/test_run.log` with timestamps.
- Output a final status: `TEST PASSED` or `TEST FAILED` based on the script's exit code.

### Manual Testing

- On Windows: Run `run_test.bat`
- On Linux/macOS: Run `./run_test.sh`

## Checking Logs

- Logs are stored in `logs/test_run.log`.
- Each run appends to the log with timestamps.
- Look for the final line: `TEST PASSED` or `TEST FAILED` to determine success.
- `TEST PASSED` indicates all tests (in this case, successful execution of the main script) completed without errors.
- `TEST FAILED` indicates an error occurred during execution.