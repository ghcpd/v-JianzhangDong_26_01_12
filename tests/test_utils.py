import os
from app import utils


def test_read_write(tmp_path):
    p = tmp_path / "foo.txt"
    utils.write_file(str(p), "hello")
    assert utils.read_file(str(p)) == "hello"
