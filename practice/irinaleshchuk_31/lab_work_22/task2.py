
import csv
from task1 import Money

items = []

with open("data/expenses.csv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        items.append(Money(float(row[2])))

print("Витрати:")
for item in sorted(items):
    print(item)

total = sum(items, Money(0))

print("Загальна сума:", total)

try:
    print(Money(10) + 5)
except TypeError as error:
    print("Помилка:", error)
