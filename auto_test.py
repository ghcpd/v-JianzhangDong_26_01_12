#!/usr/bin/env python3

import os
import sys
import subprocess
import datetime
import platform

def detect_environment():
    if platform.system() == 'Windows':
        return 'windows'
    else:
        return 'linux'  # includes macOS

def run_test_script(env):
    log_dir = 'logs'
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, 'test_run.log')
    
    timestamp = datetime.datetime.now().isoformat()
    
    with open(log_file, 'a') as log:
        log.write(f"[{timestamp}] Starting tests on {env} environment.\n")
        
        if env == 'windows':
            script = 'run_test.bat'
        else:
            script = './run_test.sh'
        
        try:
            result = subprocess.run([script], shell=True, capture_output=True, text=True)
            log.write(result.stdout)
            log.write(result.stderr)
            if result.returncode == 0:
                log.write(f"[{datetime.datetime.now().isoformat()}] TEST PASSED\n")
                print("TEST PASSED")
            else:
                log.write(f"[{datetime.datetime.now().isoformat()}] TEST FAILED\n")
                print("TEST FAILED")
        except Exception as e:
            log.write(f"[{datetime.datetime.now().isoformat()}] Error running tests: {e}\n")
            log.write(f"[{datetime.datetime.now().isoformat()}] TEST FAILED\n")
            print("TEST FAILED")

if __name__ == "__main__":
    env = detect_environment()
    run_test_script(env)