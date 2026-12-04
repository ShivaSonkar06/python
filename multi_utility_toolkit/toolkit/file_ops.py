"""
Custom module: file operations (create, write, read, append).

All files are kept inside the project's `output/` folder. Only the base name of
the supplied file name is used, so users cannot write outside that folder.
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")


def _path(file_name):
    name = os.path.basename(file_name.strip())
    if not name:
        raise ValueError("File name cannot be empty.")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    return os.path.join(OUTPUT_DIR, name)


def create_file(file_name):
    path = _path(file_name)
    if os.path.exists(path):
        raise FileExistsError("File '%s' already exists." % os.path.basename(path))
    with open(path, "w", encoding="utf-8"):
        pass
    return path


def write_file(file_name, data):
    """Write data, replacing any existing content (the file is created if missing)."""
    path = _path(file_name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(data + "\n")
    return path


def read_file(file_name):
    path = _path(file_name)
    if not os.path.exists(path):
        raise FileNotFoundError("File '%s' does not exist." % os.path.basename(path))
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def append_file(file_name, data):
    path = _path(file_name)
    if not os.path.exists(path):
        raise FileNotFoundError("File '%s' does not exist." % os.path.basename(path))
    with open(path, "a", encoding="utf-8") as f:
        f.write(data + "\n")
    return path


if __name__ == "__main__":
    try:
        create_file("demo.txt")
    except FileExistsError:
        pass
    write_file("demo.txt", "Hello from file_ops!")
    print(read_file("demo.txt"))
