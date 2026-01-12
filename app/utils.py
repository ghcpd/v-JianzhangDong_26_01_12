def read_file(path: str) -> str:
    """Read file content using UTF-8 encoding.

    Raises FileNotFoundError if the path does not exist.
    """
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path: str, content: str) -> None:
    """Write content to a file using UTF-8 encoding.

    Creates parent directories when needed.
    """
    from pathlib import Path
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
