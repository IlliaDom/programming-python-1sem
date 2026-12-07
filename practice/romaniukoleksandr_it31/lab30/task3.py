import sys
import math
from pathlib import Path
from datetime import datetime

print("Oleksandr Romaniuk, IT-31")

args = sys.argv[1:]
dry_run = "--dry-run" in args
path_args = [arg for arg in args if arg != "--dry-run"]

if len(path_args) != 1:
    print("usage: python3 task3.py [--dry-run] <dir>")
    sys.exit(2)

directory = Path(path_args[0])

if not directory.is_dir():
    print(f"error: {directory} is not a directory")
    sys.exit(1)

files = [file for file in directory.iterdir() if file.is_file()]

if not files:
    print("directory is empty")
    sys.exit(0)

files.sort(key=lambda file: file.stat().st_mtime)

moves = []

for file in files:
    modified = datetime.fromtimestamp(file.stat().st_mtime)
    folder_name = modified.strftime("%Y-%m")

    destination_folder = directory / folder_name
    destination_file = destination_folder / file.name

    moves.append((file, destination_folder, destination_file))

conflicts = []

for file, folder, destination in moves:
    if destination.exists():
        conflicts.append(destination)

if conflicts:
    print(
        f"error: {conflicts[0]} already exists, "
        "nothing was moved"
    )
    sys.exit(1)

units = ["B", "KB", "MB", "GB"]
report_lines = []

for file, folder, destination in moves:
    size = file.stat().st_size

    if size == 0:
        unit_index = 0
    else:
        unit_index = min(int(math.log(size, 1024)), 3)

    formatted_size = size / (1024 ** unit_index)
    modified = datetime.fromtimestamp(file.stat().st_mtime)

    line = (
        f"{file.name:<20}"
        f"{formatted_size:>7.1f} {units[unit_index]:<3} "
        f"{modified.strftime('%d.%m.%Y %H:%M')}  "
        f"-> {folder.name}/"
    )

    print(line)
    report_lines.append(line)

folders = set()

for file, folder, destination in moves:
    folders.add(folder.name)

if dry_run:
    print(
        f"{len(files)} files, {len(folders)} folders "
        "(dry run, nothing moved)"
    )

else:
    for file, folder, destination in moves:
        folder.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(file.read_bytes())
        file.unlink()

    print(f"{len(files)} files, {len(folders)} folders")

    script_directory = Path(__file__).resolve().parent
    reports_directory = script_directory / "reports"
    reports_directory.mkdir(exist_ok=True)

    report_date = datetime.now().strftime("%Y%m%d_%H%M")
    report_file = reports_directory / f"organize_{report_date}.txt"

    with open(report_file, "w", encoding="utf-8") as report:
        report.write("\n".join(report_lines))

    print(f"report saved to: reports/{report_file.name}")