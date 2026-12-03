
import csv
from task1 import Money
from task3 import ExpenseBook

expenses = []

with open("data/expenses.csv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        expense = (row[0], row[1], Money(float(row[2])), row[3])
        expenses.append(expense)

book = ExpenseBook(expenses)

budget = Money(6000)

total = sum((expense[2] for expense in book), Money(0))

print("Загальні витрати:", total)
print("Місячний бюджет:", budget)

if total > budget:
    print("Бюджет перевищено!")
else:
    print("Ви вкладаєтеся у свій бюджет!")

print("Залишок:", budget - total)
