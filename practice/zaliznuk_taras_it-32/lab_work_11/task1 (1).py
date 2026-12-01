# Завдання 1. Чому файл не читається
import sys

NAME = "Tars Zaliznyuk"
GROUP = "PZ-11"


def read_summary(path):
    """Return (line count, first line) of a non-empty UTF-8 text file."""
    with open(path, encoding="utf-8") as file:
        content = file.read()
    if not content.strip():
        raise ValueError("file is empty")
    lines = content.splitlines()
    return len(lines), lines[0]


def report_failure(path, message, error):
    """Print one error line to stderr and return 1 (one failed file)."""
    print(f"error: {path}: {message} ({type(error).__name__})", file=sys.stderr)
    return 1


def main():
    """Check every path from the command line and return the exit code."""
    print(f"{NAME}, {GROUP}")
    paths = sys.argv[1:]
    if not paths:
        print("usage: python3 task1.py <path> [<path> ...]", file=sys.stderr)
        return 2

    failed = 0
    for path in paths:
        try:
            count, first = read_summary(path)
        except FileNotFoundError as error:
            failed += report_failure(path, "file not found", error)
        except IsADirectoryError as error:
            failed += report_failure(path, "is a directory", error)
        except PermissionError as error:
            failed += report_failure(path, "permission denied", error)
        # UnicodeDecodeError є підкласом ValueError, тому стоїть РАНІШЕ за ValueError
        except UnicodeDecodeError as error:
            failed += report_failure(path, "not a UTF-8 text file", error)
        except ValueError as error:
            failed += report_failure(path, str(error), error)
        except OSError as error:
            failed += report_failure(path, error.strerror or "cannot be read", error)
        else:
            print(f"ok:    {path}: {count} lines, first: {first}")

    print(f"checked {len(paths)}, failed {failed}")
    return 1 if failed else 0


sys.exit(main())
