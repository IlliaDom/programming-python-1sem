# Завдання 3. Трекер витрат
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


def fail(message):
    """Print an error with the usage text and stop the program."""
    print(f"error: {message}")
    print(USAGE)
    sys.exit(1)


def is_valid_date(text):
    """Return True if text is a date in the format YYYY-MM-DD."""
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        return False
    return True


def add_expense(args):
    """Append one expense to the end of the CSV file."""
    if len(args) < 4:
        fail("add needs date, category, amount and note")
    date, category, amount_text = args[0], args[1], args[2]
    note = " ".join(args[3:]).replace(";", ",")
    if not is_valid_date(date):
        fail(f"date must look like 2026-11-23, got {date}")
    try:
        amount = float(amount_text)
    except ValueError:
        fail(f"amount must be a number, got {amount_text}")
    if amount <= 0:
        fail("amount must be positive")

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    is_new = not DATA_FILE.exists()
    with open(DATA_FILE, "a", encoding="utf-8") as file:
        if is_new:
            file.write(HEADER + "\n")
        file.write(f"{date};{category};{amount:.2f};{note}\n")
    print(f"added: {date} {category} {amount:.2f} ({note})")


def read_expenses():
    """Return a list of expenses as dicts, skipping empty and comment lines."""
    expenses = []
    if not DATA_FILE.exists():
        return expenses
    with open(DATA_FILE, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(";", 3)
            if len(parts) < 4:
                continue
            try:
                amount = float(parts[2])
            except ValueError:
                continue
            expenses.append({
                "date": parts[0],
                "category": parts[1],
                "amount": amount,
                "note": parts[3],
            })
    return expenses


def show_list():
    """Print all expenses as a table with the count and the total."""
    expenses = read_expenses()
    if not expenses:
        print("no expenses yet")
        return
    print(f"{'date':<12}{'category':<12}{'amount':>9}  note")
    total = 0
    for item in expenses:
        print(f"{item['date']:<12}{item['category']:<12}"
              f"{item['amount']:>9.2f}  {item['note']}")
        total += item["amount"]
    print(f"{len(expenses)} records, total {total:.2f}")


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
    """Build the report, save it to a file and print it."""
    expenses = read_expenses()
    if not expenses:
        print("no expenses yet")
        return
    lines = build_report(expenses)
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print()
    print("report saved to: reports/expenses_report.txt")


def main():
    """Read the command line and run the chosen command."""
    args = sys.argv[1:]
    if not args:
        print(USAGE)
        return
    command = args[0]
    if command == "add":
        add_expense(args[1:])
    elif command == "list":
        show_list()
    elif command == "report":
        show_report()
    else:
        fail(f"unknown command {command}")


main()
