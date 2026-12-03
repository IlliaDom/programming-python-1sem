import json
from datetime import datetime


class Expense:
    currency = "UAH"
    count = 0
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment
        Expense.count += 1
    @classmethod
    def set_currency(cls, code):
        cls.currency = code

    @staticmethod
    def is_valid_date(text):
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_amount(value):
        try:
            return float(value) >= 0
        except ValueError:
            return False

    @classmethod
    def from_csv_line(cls, line):
        parts = line.strip().split(";")

        if len(parts) != 4:
            return None

        date, category, amount, comment = parts

        if not cls.is_valid_date(date) or not cls.is_valid_amount(amount):
            print("Пропущено некоректний рядок:", line.strip())
            return None

        return cls(date, category, amount, comment)

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["date"],
            data["category"],
            data["amount"],
            data.get("comment", "")
        )

    @classmethod
    def from_input(cls):
        date = input("Дата: ")
        category = input("Категорія: ")
        amount = input("Сума: ")
        comment = input("Коментар: ")

        return cls(date, category, amount, comment)


# Завантаження витрат із CSV
csv_expenses = []

with open("data/expenses.csv", encoding="utf-8") as file:
    for line in file:
        if line.strip() and not line.startswith("#"):
            expense = Expense.from_csv_line(line)

            if expense is not None:
                csv_expenses.append(expense)


# Завантаження витрат із JSON
with open("data/expenses.json", encoding="utf-8") as file:
    data = json.load(file)

json_expenses = [
    Expense.from_dict(item)
    for item in data
]


# Результати
print("Витрати з CSV:", len(csv_expenses))
print("Витрати з JSON:", len(json_expenses))
print("Кількість однакова:", len(csv_expenses) == len(json_expenses))

print(
    "Перевірка дати 2026-02-30:",
    Expense.is_valid_date("2026-02-30")
)
print("Валюта:", Expense.currency)
print("Створено об'єктів:", Expense.count)

Expense.set_currency("USD")
print("Нова валюта:", Expense.currency)
