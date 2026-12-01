import csv

from task1 import Money

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

with open("data/expenses.csv", encoding="utf-8", newline="") as f:
    amounts = [float(row["amount"]) for row in csv.DictReader(f)]
items = [Money(a) for a in amounts]

ordered = sorted(items)          # працює завдяки __lt__
print("smallest:", ordered[0], "| largest:", ordered[-1])
print("top 3:", ordered[-1:-4:-1])

# Початкове значення sum() - 0 (int), тому 0 + Money(...) не спрацює:
# int.__add__ повертає NotImplemented, а у Money немає __radd__.
try:
    sum(items)
except TypeError as e:
    print("sum(items) ->", "TypeError:", e)

total = sum(items, Money(0))
print("sum(items, Money(0)):", total)
print("float sum:", f"{sum(amounts):.2f}")

try:
    Money(10) + 5
except TypeError as e:
    print("Money(10) + 5 -> TypeError:", e)
