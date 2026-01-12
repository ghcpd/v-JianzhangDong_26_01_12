from app.utils import write_file, read_file
from pathlib import Path

def test_write_and_read(tmp_path):
    p = tmp_path / "foo.txt"
    write_file(str(p), "hello")
    assert read_file(str(p)) == "hello"