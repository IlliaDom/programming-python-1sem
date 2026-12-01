# Завдання 2. Коли ви витрачаєте гроші
import math
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

print("Tars Zaliznyuk, PZ-11")

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"


def parse_line(line):
    """Parse 'date;category;amount;note' into (date, amount) or raise ValueError."""
    parts = line.split(";", 3)
    if len(parts) < 4:
        raise ValueError(f"expected 4 fields, got {len(parts)}")
    try:
        day = datetime.strptime(parts[0], "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"bad date '{parts[0]}'") from None
    try:
        amount = float(parts[2])
    except ValueError:
        raise ValueError(f"bad amount '{parts[2]}'") from None
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount:.2f}")
    return day, amount


def read_expenses(path):
    """Return a list of (date, amount); bad lines are reported to stderr."""
    records = []
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                records.append(parse_line(line))
            except ValueError as error:
                print(f"warning: line {number} skipped: {error}", file=sys.stderr)
    return records


def days_in_month(day):
    """Return the number of days in the month of the given date."""
    first = day.replace(day=1)
    if first.month == 12:
        next_first = date(first.year + 1, 1, 1)
    else:
        next_first = date(first.year, first.month + 1, 1)
    return (next_first - first).days


def main():
    """Analyse expenses by dates and return the exit code."""
    try:
        records = read_expenses(DATA_FILE)
    except FileNotFoundError:
        print("error: data/expenses.csv not found", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("error: data/expenses.csv is not a UTF-8 text file", file=sys.stderr)
        return 1
    if not records:
        print("error: no valid records", file=sys.stderr)
        return 1

    per_date = {}
    for day, amount in records:
        per_date[day] = per_date.get(day, 0) + amount

    first = min(per_date)
    last = max(per_date)
    period_days = (last - first).days + 1
    print(f"period: {first:%d.%m.%Y (%A)} - {last:%d.%m.%Y (%A)}, {period_days} days")
    print()

    # Витрати за днями тижня: від понеділка до неділі
    per_weekday = [0.0] * 7
    for day, amount in per_date.items():
        per_weekday[day.weekday()] += amount
    monday = date(2024, 1, 1)  # будь-який понеділок, лише для назв днів
    print(f"{'weekday':<13}total")
    for index in range(7):
        name = (monday + timedelta(days=index)).strftime("%A")
        print(f"{name:<13}{per_weekday[index]:>6.2f}")
    print()

    # Усі дні періоду; дні без витрат = 0
    daily = []
    for offset in range(period_days):
        daily.append(per_date.get(first + timedelta(days=offset), 0.0))
    total = math.fsum(daily)
    mean = total / period_days
    deviation = math.sqrt(math.fsum((value - mean) ** 2 for value in daily) / period_days)
    print(f"{'total:':<14}{total:.2f}")
    print(f"{'per day:':<14}{mean:.2f} +- {deviation:.2f}")

    top_day = max(per_date, key=per_date.get)
    print(f"top day: {top_day:%d.%m.%Y (%A)}, {per_date[top_day]:.2f}")
    print(f"no-spend days: {daily.count(0.0)}")

    month_days = days_in_month(last)
    days_left = month_days - last.day
    print(f"days in {last:%B}: {month_days}, left after {last:%d.%m}: {days_left}")
    print(f"month forecast: {mean * month_days:.2f}")

    # Перевірка обчислення кількості днів у місяці
    print()
    for check in (date(2026, 12, 15), date(2028, 2, 10)):
        print(f"check {check}: {days_in_month(check)} days in month")
    return 0


sys.exit(main())
