def read_file(path, encoding='utf-8') -> str:
    try:
        with open(path, 'r', encoding=encoding) as f:
            return f.read()
    except FileNotFoundError:
        raise

def write_file(path, content, encoding='utf-8') -> None:
    with open(path, 'w', encoding=encoding) as f:
        f.write(content)
