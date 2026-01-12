from typing import Optional
import os

def read_file(path: str) -> Optional[str]:
    """Read file contents.
    
    Args:
        path: File path to read
        
    Returns:
        File contents or None if file does not exist
        
    Raises:
        FileNotFoundError: If file does not exist
        IOError: If file cannot be read
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except IOError as e:
        raise IOError(f"Error reading file {path}: {str(e)}")

def write_file(path: str, content: str) -> None:
    """Write content to file.
    
    Args:
        path: File path to write to
        content: Content to write
        
    Raises:
        IOError: If file cannot be written
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except IOError as e:
        raise IOError(f"Error writing file {path}: {str(e)}")
