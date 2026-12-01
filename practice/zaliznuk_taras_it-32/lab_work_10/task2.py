# Завдання 2. Пам'ять між запусками
from datetime import datetime
from pathlib import Path

NAME = "Tars Zaliznyuk"


def count_runs(path):
    """Return the number of non-empty lines in the log, or 0 if it is missing."""
    if not path.exists():
        return 0
    count = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                count += 1
    return count


def add_run(path, number):
    """Append one record 'number;date time;name' to the end of the log."""
    path.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{number};{stamp};{NAME}\n")


def show_history(path, last=3):
    """Print the total, the last records as a table and the first run time."""
    records = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(line.strip().split(";"))
    print(f"runs so far: {len(records)}")
    print("last runs:")
    for number, stamp, who in records[-last:]:
        print(f"  #{number:>2}  {stamp}  {who}")
    print(f"first run was at {records[0][1]}")


def main():
    """Count this run, save it and show the history."""
    path = Path(__file__).resolve().parent / "data" / "runs.log"
    is_first = not path.exists()
    number = count_runs(path) + 1
    add_run(path, number)
    print(f"Hello, {NAME}! This is run number {number}.")
    if is_first:
        print("The file data/runs.log was just created.")
    show_history(path)


main()
