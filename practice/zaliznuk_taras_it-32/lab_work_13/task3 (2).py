# Завдання 3. Сортувальник файлів
import math
import sys
from datetime import datetime
from pathlib import Path

NAME = "Tars Zaliznyuk"
GROUP = "PZ-11"
USAGE = "usage: python3 task3.py [--dry-run] <dir>"
UNITS = ["B", "KB", "MB", "GB"]


def human_size(size):
    """Return the size as text with a unit chosen via math.log."""
    if size == 0:
        return "0 B"
    index = min(int(math.log(size, 1024)), len(UNITS) - 1)
    if index == 0:
        return f"{size} B"
    return f"{size / 1024 ** index:.1f} {UNITS[index]}"


def collect_files(directory):
    """Return files of the directory as dicts, sorted from oldest to newest."""
    files = []
    for path in directory.iterdir():
        if path.is_file():
            info = path.stat()
            modified = datetime.fromtimestamp(info.st_mtime)
            files.append({
                "path": path,
                "size": info.st_size,
                "modified": modified,
                "folder": modified.strftime("%Y-%m"),
            })
    files.sort(key=lambda item: item["modified"])
    return files


def find_conflict(directory, files):
    """Return the first target path that already exists, or None."""
    for item in files:
        target = directory / item["folder"] / item["path"].name
        if target.exists():
            return target
    return None


def make_lines(files):
    """Return the plan lines: name, size, modification date and target folder."""
    width = max(18, max(len(item["path"].name) for item in files) + 2)
    lines = []
    for item in files:
        lines.append(f"{item['path'].name:<{width}}{human_size(item['size']):>10}  "
                     f"{item['modified']:%d.%m.%Y %H:%M}  -> {item['folder']}/")
    return lines


def main():
    """Parse arguments, show the plan, move files and return the exit code."""
    print(f"{NAME}, {GROUP}")
    args = sys.argv[1:]
    dry_run = "--dry-run" in args
    rest = [arg for arg in args if arg != "--dry-run"]
    if len(rest) != 1 or rest[0].startswith("--"):
        print(USAGE, file=sys.stderr)
        return 2

    directory = Path(rest[0])
    if not directory.is_dir():
        print(f"error: {directory} is not a directory", file=sys.stderr)
        return 1

    files = collect_files(directory)
    if not files:
        print(f"no files in {directory}, nothing to do")
        return 0

    # Усі конфлікти перевіряються ДО переміщення першого файлу
    conflict = find_conflict(directory, files)
    if conflict is not None:
        print(f"error: {conflict} already exists, nothing was moved", file=sys.stderr)
        return 1

    lines = make_lines(files)
    for line in lines:
        print(line)
    folders = {item["folder"] for item in files}
    summary = f"{len(files)} files, {len(folders)} folders"

    if dry_run:
        print(f"{summary} (dry run, nothing moved)")
        return 0

    try:
        for item in files:
            target_dir = directory / item["folder"]
            target_dir.mkdir(exist_ok=True)
            item["path"].rename(target_dir / item["path"].name)
    except OSError as error:
        print(f"error: move failed: {error}", file=sys.stderr)
        return 1
    print(summary)

    started = datetime.now()
    report_path = (Path(__file__).resolve().parent / "reports"
                   / f"organize_{started:%Y%m%d_%H%M}.txt")
    report_path.parent.mkdir(exist_ok=True)
    report_lines = [f"Organize report for {directory}", f"Run at {started:%d.%m.%Y %H:%M}", ""]
    report_lines += lines + ["", summary]
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print(f"report saved to: reports/{report_path.name}")
    return 0


sys.exit(main())
