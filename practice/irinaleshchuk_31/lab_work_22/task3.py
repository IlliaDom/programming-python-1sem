
import csv
from task1 import Money


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses or []

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(expense[1] == category for expense in self.expenses)

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self.expenses + other.expenses)

    def __str__(self):
        total = sum((expense[2] for expense in self.expenses), Money(0))
        return f"Кількість витрат: {len(self)}\nЗагальна сума: {total}"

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


first_half = []
second_half = []

with open("data/expenses.csv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        expense = (row[0], row[1], Money(float(row[2])), row[3])

        if int(row[0].split("-")[2]) <= 15:
            first_half.append(expense)
        else:
            second_half.append(expense)

book1 = ExpenseBook(first_half)
book2 = ExpenseBook(second_half)

book = book1 + book2

print("Перша половина:", book1)
print("Друга половина:", book2)
print("Об'єднана книга:", book)
print("Кількість записів:", len(book))
print("Категорія food є:", "food" in book)
print("Перша витрата:", book[0])

print("Усі витрати:")
for expense in book:
    print(expense)
