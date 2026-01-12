# utils.py
from typing import Optional
import tempfile
import os


def read_file(path: str, encoding: str = "utf-8") -> str:
    """Read and return file contents. Raises FileNotFoundError with an explanatory message."""
    try:
        with open(path, "r", encoding=encoding) as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"file not found: {path}")


def write_file(path: str, content: str, encoding: str = "utf-8") -> None:
    """Atomically write `content` to `path`."""
    dirpath = os.path.dirname(path) or "."
    fd, tmp_path = tempfile.mkstemp(dir=dirpath)
    try:
        with os.fdopen(fd, "w", encoding=encoding) as f:
            f.write(content)
        os.replace(tmp_path, path)
    finally:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
