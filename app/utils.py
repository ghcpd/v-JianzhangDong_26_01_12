"""Utility helpers for small file operations."""
from __future__ import annotations

from typing import Optional


def read_file(path: str, encoding: str = "utf-8") -> str:
    """Read a file and return its contents as a string.

    Raises FileNotFoundError or UnicodeDecodeError as appropriate.
    """
    with open(path, "r", encoding=encoding) as f:
        return f.read()


def write_file(path: str, content: str, encoding: str = "utf-8") -> None:
    """Write a string to a file using UTF-8 by default."""
    with open(path, "w", encoding=encoding) as f:
        f.write(content)
