#!/usr/bin/env python3
import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = 'logs'
LOG_FILE = os.path.join(LOG_DIR, 'test_run.log')


def make_log_dir():
    os.makedirs(LOG_DIR, exist_ok=True)


def timestamp():
    return datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')


def run_script(command, shell=False):
    proc = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=shell, universal_newlines=True)
    out_lines = []
    for line in proc.stdout:
        out_lines.append(line)
    proc.wait()
    return proc.returncode, ''.join(out_lines)


def main():
    make_log_dir()
    system = platform.system()
    is_docker = os.path.exists('/.dockerenv') or os.environ.get('IN_DOCKER') == '1'

    if system == 'Windows':
        cmd = ['cmd', '/c', 'run_test.bat']
        shell = False
    else:
        # for Linux/macOS/Docker
        cmd = ['bash', 'run_test.sh']
        shell = False

    start_ts = timestamp()
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f'Test run started: {start_ts}\n')

    rc, output = run_script(cmd, shell=shell)

    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(output)
        end_ts = timestamp()
        if rc == 0:
            f.write(f'{end_ts} TEST PASSED\n')
        else:
            f.write(f'{end_ts} TEST FAILED (exit code {rc})\n')

    if rc == 0:
        print('TEST PASSED')
    else:
        print('TEST FAILED')
    raise SystemExit(rc)


if __name__ == '__main__':
    main()
