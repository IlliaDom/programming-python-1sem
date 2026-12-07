import sys
import math
from pathlib import Path
from datetime import date, timedelta

print("Oleksandr Romaniuk, IT-31")

script_directory = Path(__file__).resolve().parent
csv_file = script_directory / "data" / "expenses.csv"

if not csv_file.exists():
    print(f"error: file {csv_file} does not exist", file=sys.stderr)
    sys.exit(1)

expenses = []

with open(csv_file, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        try:
            parts = line.split(";")

            if len(parts) != 4:
                raise ValueError("incorrect number of fields")

            date_text, category, amount_text, comment = parts

            try:
                expense_date = date.fromisoformat(date_text)
            except ValueError:
                expense_date = date.strptime(date_text, "%d.%m.%Y")

            amount = float(amount_text)

            if not math.isfinite(amount):
                raise ValueError("invalid amount")

            expenses.append((expense_date, amount))

        except ValueError as error:
            print(
                f"warning: line {line_number}: {error}",
                file=sys.stderr
            )

if not expenses:
    print("error: no valid expenses")
    sys.exit(1)

first_date = min(item[0] for item in expenses)
last_date = max(item[0] for item in expenses)

period_days = (last_date - first_date).days + 1

print(
    f"period: {first_date.strftime('%d.%m.%Y')} "
    f"({first_date.strftime('%A')}) - "
    f"{last_date.strftime('%d.%m.%Y')} "
    f"({last_date.strftime('%A')}), "
    f"{period_days} days"
)

daily_expenses = {}

current_date = first_date

while current_date <= last_date:
    daily_expenses[current_date] = []

    current_date += timedelta(days=1)

for expense_date, amount in expenses:
    daily_expenses[expense_date].append(amount)

daily_totals = {}

for expense_date, amounts in daily_expenses.items():
    daily_totals[expense_date] = math.fsum(amounts)

weekday_totals = [0.0] * 7

for expense_date, total in daily_totals.items():
    weekday = expense_date.weekday()
    weekday_totals[weekday] += total

print()
print("weekday      total")

for weekday in range(7):
    weekday_name = date(2026, 1, 5 + weekday).strftime("%A")
    print(f"{weekday_name:<12} {weekday_totals[weekday]:>8.2f}")

total = math.fsum(daily_totals.values())

average = total / period_days

variance = math.fsum(
    (amount - average) ** 2
    for amount in daily_totals.values()
) / period_days

standard_deviation = math.sqrt(variance)

print()
print(f"total:        {total:.2f}")
print(f"per day:      {average:.2f} +- {standard_deviation:.2f}")

top_day = max(daily_totals, key=daily_totals.get)

print(
    f"top day:      {top_day.strftime('%d.%m.%Y')} "
    f"({top_day.strftime('%A')}), "
    f"{daily_totals[top_day]:.2f}"
)

no_spend_days = sum(
    1 for amount in daily_totals.values() if amount == 0
)

print(f"no-spend days: {no_spend_days}")

first_of_month = last_date.replace(day=1)

if last_date.month == 12:
    first_of_next_month = date(last_date.year + 1, 1, 1)
else:
    first_of_next_month = date(
        last_date.year,
        last_date.month + 1,
        1
    )

days_in_month = (first_of_next_month - first_of_month).days

days_left = days_in_month - last_date.day

month_forecast = average * days_in_month

month_name = last_date.strftime("%B")

print(
    f"days in {month_name}: {days_in_month}, "
    f"left after {last_date.strftime('%d.%m')}: {days_left}"
)

print(f"month forecast: {month_forecast:.2f}")