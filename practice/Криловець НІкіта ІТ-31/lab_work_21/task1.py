import json
from datetime import datetime


class Expense:
    currency = "UAH"
    created_count = 0

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        Expense.created_count += 1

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
            return not isinstance(value, bool) and float(value) >= 0
        except (ValueError, TypeError):
            return False

    @classmethod
    def from_csv_line(cls, line):
        try:
            date, category, amount, comment = line.strip().split(";", 3)

            if not cls.is_valid_date(date):
                raise ValueError("Некоректна дата")

            if not category.strip():
                raise ValueError("Порожня категорія")

            if not cls.is_valid_amount(amount):
                raise ValueError("Некоректна сума")

            return cls(date, category, float(amount), comment)

        except ValueError as error:
            print(f"Рядок пропущено: {error}")
            return None

    @classmethod
    def from_dict(cls, data):
        date = data["date"]
        category = data["category"]
        amount = data["amount"]
        comment = data.get("comment", "")

        if not cls.is_valid_date(date):
            raise ValueError("Некоректна дата")

        if not category.strip():
            raise ValueError("Порожня категорія")

        if not cls.is_valid_amount(amount):
            raise ValueError("Некоректна сума")

        return cls(date, category, float(amount), comment)

    @classmethod
    def from_input(cls):
        date = input("Введіть дату (YYYY-MM-DD): ")
        category = input("Введіть категорію: ")
        amount = input("Введіть суму: ")
        comment = input("Введіть коментар: ")

        if not cls.is_valid_date(date):
            print("Некоректна дата!")
            return None

        if not cls.is_valid_amount(amount):
            print("Некоректна сума!")
            return None

        return cls(date, category, float(amount), comment)

    @classmethod
    def set_currency(cls, code):
        cls.currency = code

    def __str__(self):
        return f"{self.category}: {self.amount:.2f} {self.currency}"


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")
    print("Дата народження: 08.05.2009")

    csv_expenses = []

    with open("data/expenses.csv", "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith("#") or line.startswith("date;"):
                continue

            if not line.strip():
                continue

            expense = Expense.from_csv_line(line)

            if expense is not None:
                csv_expenses.append(expense)

    with open("data/expenses.json", "r", encoding="utf-8") as file:
        json_data = json.load(file)

    json_expenses = []

    for item in json_data:
        try:
            json_expenses.append(Expense.from_dict(item))
        except (ValueError, KeyError, AttributeError) as error:
            print(f"Запис пропущено: {error}")

    print("\nЗавантаження витрат:")
    print(f"Кількість записів CSV: {len(csv_expenses)}")
    print(f"Кількість записів JSON: {len(json_expenses)}")

    print("\nПеревірка даних:")
    print(Expense.is_valid_date("2026-02-30"))
    print(Expense.is_valid_amount("150.50"))

    print("\nПриклад витрат:")
    for expense in csv_expenses[:3]:
        print(expense)

    print("\nЗміна валюти:")
    Expense.set_currency("USD")

    for expense in csv_expenses[:3]:
        print(expense)

    Expense.set_currency("UAH")

    print("\nСтворено об'єктів:", Expense.created_count)

    print("\nДодавання витрати з клавіатури:")
    new_expense = Expense.from_input()

    if new_expense is not None:
        print("Створено:", new_expense)
