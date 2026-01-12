import os
import sys
import subprocess


def test_auto_test_runs_and_writes_log(tmp_path, monkeypatch):
    logdir = tmp_path / "logs"
    logdir.mkdir()
    logfile = logdir / "test_run.log"

    env = os.environ.copy()
    # instruct auto_test.py to run a single fast test to avoid recursion
    env["AUTO_TEST_CMD"] = f"{sys.executable} -m pytest -q tests/test_utils.py::test_read_write"
    env["LOG_PATH"] = str(logfile)

    res = subprocess.run([sys.executable, "auto_test.py"], env=env, cwd=os.getcwd())
    assert res.returncode == 0

    content = logfile.read_text(encoding="utf-8")
    assert "TEST PASSED" in content
