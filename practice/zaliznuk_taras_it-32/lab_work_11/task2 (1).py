# Завдання 2. Копіювання файлів
import os
import sys
from pathlib import Path

NAME = "Tars Zaliznyuk"
GROUP = "PZ-11"
USAGE = "usage: python3 task2.py [--force] <source> <destination>"


def find_problem(source, destination, force):
    """Return an error message if the copy is impossible, otherwise None."""
    if not source.exists():
        return f"source {source} not found"
    if source.is_dir():
        return f"source {source} is a directory, not a file"
    if destination.is_dir():
        return f"destination {destination} is a directory, not a file"
    if destination.exists() and os.path.samefile(source, destination):
        return "source and destination are the same file"
    if not destination.parent.exists():
        return f"destination folder {destination.parent} not found"
    if destination.exists() and not force:
        return f"{destination} already exists, use --force to overwrite"
    return None


def copy_text_file(source, destination):
    """Copy a text file; return an error message or None on success."""
    try:
        text = source.read_text(encoding="utf-8")
        destination.write_text(text, encoding="utf-8")
    except UnicodeDecodeError:
        return f"source {source} is not a UTF-8 text file"
    except PermissionError:
        return "permission denied"
    except OSError as error:
        return error.strerror or "copy failed"
    return None


def main():
    """Parse the command line, copy the file and return the exit code."""
    print(f"{NAME}, {GROUP}")
    args = sys.argv[1:]
    force = "--force" in args
    paths = [arg for arg in args if arg != "--force"]
    if len(paths) != 2 or any(arg.startswith("--") for arg in paths):
        print(USAGE, file=sys.stderr)
        return 2

    source, destination = Path(paths[0]), Path(paths[1])
    problem = find_problem(source, destination, force)
    if problem is None:
        problem = copy_text_file(source, destination)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"copied: {source} -> {destination}")
    return 0


sys.exit(main())
