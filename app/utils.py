"""Small file utilities with explicit encoding and safer writes."""
from __future__ import annotations
import tempfile
import os
from typing import Optional


def read_file(path: str, encoding: str = "utf-8") -> str:
    """Read a text file and return its contents. Raises IOError on failure."""
    with open(path, "r", encoding=encoding) as fh:
        return fh.read()


def write_file(path: str, content: str, encoding: str = "utf-8") -> None:
    """Write a file atomically (write temp -> replace)."""
    dirpath = os.path.dirname(path) or "."
    fd, tmppath = tempfile.mkstemp(dir=dirpath)
    try:
        with os.fdopen(fd, "w", encoding=encoding) as fh:
            fh.write(content)
        os.replace(tmppath, path)
    finally:
        if os.path.exists(tmppath):
            try:
                os.remove(tmppath)
            except Exception:
                pass
