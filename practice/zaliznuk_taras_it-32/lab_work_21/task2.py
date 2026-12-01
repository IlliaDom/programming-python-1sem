from task1 import Expense

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

# Статичні методи викликаються без створення обʼєкта
for text in ("2026-11-15", "2026-02-30", "15.11.2026", ""):
    print(f"is_valid_date({text!r}): {Expense.is_valid_date(text)}")
for value in ("85.50", "abc", "-5", "0"):
    print(f"is_valid_amount({value!r}): {Expense.is_valid_amount(value)}")

# Некоректні рядки пропускаються з повідомленням
lines = [
    "2026-11-01;food;85.50;lunch",
    "2026-02-30;food;50;wrong date",
    "2026-11-02;transport;abc;wrong amount",
    "2026-11-03;fun",
    "2026-11-04;fun;250;cinema",
]
good = []
for number, line in enumerate(lines, start=1):
    try:
        good.append(Expense.from_csv_line(line))
    except ValueError as e:
        print(f"line {number} skipped: {e}")
print(f"valid: {len(good)} of {len(lines)}")
