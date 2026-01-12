#!/usr/bin/env python3
"""
Automatic test execution script with environment detection.

This script:
1. Detects the current environment (Windows/Linux/Docker)
2. Runs the corresponding test script
3. Logs all output to logs/test_run.log with timestamp
4. Saves final status (TEST PASSED or TEST FAILED)
"""

import os
import sys
import platform
import subprocess
import datetime
from pathlib import Path
from typing import Tuple

# Ensure logs directory exists
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "test_run.log"


def get_timestamp() -> str:
    """Get current timestamp in ISO format."""
    return datetime.datetime.now().isoformat()


def log_message(message: str, to_console: bool = True) -> None:
    """Log message to both file and console.
    
    Args:
        message: Message to log
        to_console: Whether to also print to console
    """
    timestamp = get_timestamp()
    log_entry = f"[{timestamp}] {message}"
    
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry + "\n")
    
    if to_console:
        print(log_entry)


def detect_environment() -> str:
    """Detect the current environment.
    
    Returns:
        Environment type: 'windows', 'linux', 'darwin', or 'docker'
    """
    # Check if running in Docker
    if os.path.exists("/.dockerenv"):
        return "docker"
    
    # Check OS
    system = platform.system()
    if system == "Windows":
        return "windows"
    elif system == "Darwin":
        return "darwin"
    else:
        return "linux"


def run_windows_tests() -> Tuple[int, str]:
    """Run tests on Windows.
    
    Returns:
        Tuple of (exit_code, test_script_name)
    """
    log_message("=== Windows Environment Detected ===", to_console=True)
    log_message("Running tests using run_test.bat", to_console=True)
    
    # Check if script exists
    if not Path("run_test.bat").exists():
        log_message("ERROR: run_test.bat not found", to_console=True)
        return 1, "run_test.bat"
    
    try:
        # Run the batch script
        result = subprocess.run(
            ["cmd", "/c", "run_test.bat"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        # Log output
        if result.stdout:
            log_message("STDOUT:", to_console=False)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(result.stdout)
        
        if result.stderr:
            log_message("STDERR:", to_console=False)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(result.stderr)
        
        log_message(f"Exit code: {result.returncode}", to_console=True)
        return result.returncode, "run_test.bat"
        
    except subprocess.TimeoutExpired:
        log_message("ERROR: Test execution timed out (>300 seconds)", to_console=True)
        return 1, "run_test.bat"
    except Exception as e:
        log_message(f"ERROR: Failed to run tests: {str(e)}", to_console=True)
        return 1, "run_test.bat"


def run_unix_tests() -> Tuple[int, str]:
    """Run tests on Linux/macOS.
    
    Returns:
        Tuple of (exit_code, test_script_name)
    """
    system = platform.system()
    os_name = "macOS" if system == "Darwin" else "Linux"
    
    log_message(f"=== {os_name} Environment Detected ===", to_console=True)
    log_message("Running tests using run_test.sh", to_console=True)
    
    # Check if script exists
    if not Path("run_test.sh").exists():
        log_message("ERROR: run_test.sh not found", to_console=True)
        return 1, "run_test.sh"
    
    try:
        # Make script executable
        os.chmod("run_test.sh", 0o755)
        
        # Run the shell script
        result = subprocess.run(
            ["bash", "run_test.sh"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        # Log output
        if result.stdout:
            log_message("STDOUT:", to_console=False)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(result.stdout)
        
        if result.stderr:
            log_message("STDERR:", to_console=False)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(result.stderr)
        
        log_message(f"Exit code: {result.returncode}", to_console=True)
        return result.returncode, "run_test.sh"
        
    except subprocess.TimeoutExpired:
        log_message("ERROR: Test execution timed out (>300 seconds)", to_console=True)
        return 1, "run_test.sh"
    except Exception as e:
        log_message(f"ERROR: Failed to run tests: {str(e)}", to_console=True)
        return 1, "run_test.sh"


def run_docker_tests() -> Tuple[int, str]:
    """Run tests in Docker environment.
    
    Returns:
        Tuple of (exit_code, test_script_name)
    """
    log_message("=== Docker Environment Detected ===", to_console=True)
    log_message("Running tests as Linux-based container", to_console=True)
    
    # Check if script exists
    if not Path("run_test.sh").exists():
        log_message("ERROR: run_test.sh not found", to_console=True)
        return 1, "run_test.sh"
    
    try:
        # Make script executable
        os.chmod("run_test.sh", 0o755)
        
        # Run the shell script (same as Unix)
        result = subprocess.run(
            ["bash", "run_test.sh"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        # Log output
        if result.stdout:
            log_message("STDOUT:", to_console=False)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(result.stdout)
        
        if result.stderr:
            log_message("STDERR:", to_console=False)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(result.stderr)
        
        log_message(f"Exit code: {result.returncode}", to_console=True)
        return result.returncode, "run_test.sh"
        
    except subprocess.TimeoutExpired:
        log_message("ERROR: Test execution timed out (>300 seconds)", to_console=True)
        return 1, "run_test.sh"
    except Exception as e:
        log_message(f"ERROR: Failed to run tests: {str(e)}", to_console=True)
        return 1, "run_test.sh"


def main() -> int:
    """Main entry point for auto test execution.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    # Initialize log file with header
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write("\n" + "=" * 80 + "\n")
        f.write(f"Test run started at {get_timestamp()}\n")
        f.write("=" * 80 + "\n")
    
    print("=" * 80)
    print("Automatic Test Execution Script")
    print("=" * 80)
    print()
    
    # Detect environment
    env = detect_environment()
    log_message(f"Environment detected: {env}", to_console=True)
    
    # Run appropriate tests
    exit_code = 0
    script_name = ""
    
    if env == "windows":
        exit_code, script_name = run_windows_tests()
    elif env in ["linux", "docker"]:
        if env == "docker":
            exit_code, script_name = run_docker_tests()
        else:
            exit_code, script_name = run_unix_tests()
    elif env == "darwin":
        exit_code, script_name = run_unix_tests()
    else:
        log_message(f"ERROR: Unknown environment: {env}", to_console=True)
        exit_code = 1
        script_name = "unknown"
    
    # Log final status
    print()
    print("=" * 80)
    
    if exit_code == 0:
        final_status = "TEST PASSED"
        print(final_status)
    else:
        final_status = "TEST FAILED"
        print(final_status)
    
    log_message(final_status, to_console=False)
    log_message(f"Test run completed at {get_timestamp()}", to_console=False)
    log_message("=" * 80, to_console=False)
    
    print("=" * 80)
    print()
    print(f"Log file saved to: {LOG_FILE.absolute()}")
    print()
    
    return exit_code


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        log_message("ERROR: Test execution interrupted by user", to_console=True)
        sys.exit(1)
    except Exception as e:
        log_message(f"FATAL ERROR: {str(e)}", to_console=True)
        sys.exit(1)
