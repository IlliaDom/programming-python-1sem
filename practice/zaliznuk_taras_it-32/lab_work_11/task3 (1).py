# Завдання 3. Трекер витрат, який не боїться поганих даних
import sys
from datetime import datetime
from pathlib import Path

NAME = "Tars Zaliznyuk"
GROUP = "PZ-11"
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "expenses.csv"
REPORT_FILE = BASE_DIR / "reports" / "expenses_report.txt"
HEADER = "# date;category;amount;note"
USAGE = (
    "usage: python3 task3.py add <date> <category> <amount> <note>\n"
    "       python3 task3.py list\n"
    "       python3 task3.py report"
)


def parse_fields(date, category, amount_text, note):
    """Validate one expense and return (date, category, amount, note).

    The same rules are used when reading the file and in the add command.
    Raises ValueError with the reason if something is wrong.
    """
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError(f"bad date '{date}'") from None
    if not category.strip():
        raise ValueError("empty category")
    try:
        amount = float(amount_text)
    except ValueError:
        raise ValueError(f"bad amount '{amount_text}'") from None
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount:.2f}")
    if not note.strip():
        raise ValueError("empty note")
    return date, category.strip(), amount, note.strip()


def parse_line(line):
    """Parse one CSV line into a record dict or raise ValueError."""
    parts = line.split(";", 3)
    if len(parts) < 4:
        raise ValueError(f"expected 4 fields, got {len(parts)}")
    date, category, amount, note = parse_fields(*parts)
    return {"date": date, "category": category, "amount": amount, "note": note}


def check_data_path():
    """Raise IsADirectoryError if the data path is a directory (any OS)."""
    if DATA_FILE.is_dir():
        raise IsADirectoryError(str(DATA_FILE))


def read_expenses():
    """Return (records, skipped); skipped holds (line number, reason) pairs."""
    check_data_path()
    records = []
    skipped = []
    with open(DATA_FILE, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                records.append(parse_line(line))
            except ValueError as error:
                skipped.append((number, str(error)))
    return records, skipped


def print_skipped(skipped):
    """Print the list of skipped lines to stderr."""
    if skipped:
        print(f"skipped {len(skipped)} bad line(s):", file=sys.stderr)
        for number, reason in skipped:
            print(f"  line {number}: {reason}", file=sys.stderr)


def add_expense(args):
    """Validate and append one expense; return the exit code."""
    if len(args) < 4:
        print("error: add needs date, category, amount and note", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2
    note = " ".join(args[3:]).replace(";", ",")
    try:
        date, category, amount, note = parse_fields(args[0], args[1], args[2], note)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        print("nothing was added", file=sys.stderr)
        return 1

    check_data_path()
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    is_new = not DATA_FILE.exists()
    with open(DATA_FILE, "a", encoding="utf-8") as file:
        if is_new:
            file.write(HEADER + "\n")
        file.write(f"{date};{category};{amount:.2f};{note}\n")
    print(f"added: {date} {category} {amount:.2f} ({note})")
    return 0


def show_list():
    """Print all valid expenses as a table; return the exit code."""
    records, skipped = read_expenses()
    if not records:
        print("no valid records")
    else:
        print(f"{'date':<12}{'category':<12}{'amount':>9}  note")
        total = 0
        for item in records:
            print(f"{item['date']:<12}{item['category']:<12}"
                  f"{item['amount']:>9.2f}  {item['note']}")
            total += item["amount"]
        print(f"{len(records)} records, total {total:.2f}")
    print_skipped(skipped)
    return 0


def build_report(expenses):
    """Return the report as a list of text lines."""
    total = sum(item["amount"] for item in expenses)
    dates = sorted(item["date"] for item in expenses)
    first, last = dates[0], dates[-1]
    days_in_period = (datetime.strptime(last, "%Y-%m-%d")
                      - datetime.strptime(first, "%Y-%m-%d")).days + 1

    categories = {}
    per_day = {}
    for item in expenses:
        stats = categories.setdefault(item["category"], [0, 0.0])
        stats[0] += 1
        stats[1] += item["amount"]
        per_day[item["date"]] = per_day.get(item["date"], 0) + item["amount"]

    lines = [
        f"Expenses report for {NAME} ({GROUP})",
        f"Period: {first} .. {last}",
        f"Records: {len(expenses)}",
        "",
        f"{'category':<10}{'count':>8}{'total':>10}{'share':>8}  chart",
        "-" * 52,
    ]
    ranking = sorted(categories.items(), key=lambda pair: pair[1][1], reverse=True)
    for category, (count, amount) in ranking:
        share = amount / total * 100
        chart = "#" * int(share / 5 + 0.5)  # один символ на кожні 5 %
        lines.append(f"{category:<10}{count:>8}{amount:>10.2f}"
                     f"{share:>7.1f}%  {chart}")
    lines.append("-" * 52)
    lines.append(f"{'total':<10}{len(expenses):>8}{total:>10.2f}{'100.0%':>8}")
    lines.append("")

    top_day = max(per_day, key=per_day.get)
    priciest = max(expenses, key=lambda item: item["amount"])
    lines.append(f"Top day: {top_day} ({per_day[top_day]:.2f})")
    lines.append(f"Most expensive: {priciest['category']} "
                 f"{priciest['amount']:.2f} ({priciest['note']})")
    lines.append(f"Average per day: {total / days_in_period:.2f}")
    return lines


def show_report():
    """Build, save and print the report; return the exit code."""
    records, skipped = read_expenses()
    if not records:
        print("error: nothing to report, no valid records", file=sys.stderr)
        print_skipped(skipped)
        return 1
    lines = build_report(records)
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print()
    print("report saved to: reports/expenses_report.txt")
    print_skipped(skipped)
    return 0


def run(args):
    """Run the command; every problem with the data file is handled here."""
    command = args[0]
    try:
        if command == "add":
            return add_expense(args[1:])
        if command == "list":
            return show_list()
        if command == "report":
            return show_report()
    except FileNotFoundError:
        print("error: data/expenses.csv not found, add an expense first",
              file=sys.stderr)
    except IsADirectoryError:
        print("error: data/expenses.csv is a directory, not a file",
              file=sys.stderr)
    except UnicodeDecodeError:
        print("error: data/expenses.csv is not a UTF-8 text file",
              file=sys.stderr)
    except PermissionError:
        print("error: no permission to use data/expenses.csv", file=sys.stderr)
    else:
        print(f"error: unknown command {command}", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2
    return 1


def main():
    """Read the command line and return the exit code."""
    print(f"{NAME}, {GROUP}")
    args = sys.argv[1:]
    if not args:
        print(USAGE, file=sys.stderr)
        return 2
    return run(args)


sys.exit(main())
