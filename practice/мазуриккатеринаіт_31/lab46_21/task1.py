# Завдання 1. Альтернативні конструктори Expense
import csv
import json
import math
import sys
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
BIRTH_DATE = "2008-12-31"


class Expense:
    currency = "UAH"
    count = 0

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        Expense.count += 1

    @staticmethod
    def is_valid_date(text):
        if not isinstance(text, str):
            return False
        try:
            parsed = datetime.strptime(text, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d") == text
        except ValueError:
            return False

    @staticmethod
    def is_valid_amount(value):
        if isinstance(value, bool):
            return False
        try:
            amount = float(value)
            return math.isfinite(amount) and amount >= 0
        except (ValueError, TypeError, OverflowError):
            return False

    @classmethod
    def from_csv_line(cls, line):
        try:
            fields = next(csv.reader([line.strip()], delimiter=";", strict=True))
            if len(fields) != 4:
                raise ValueError("потрібно чотири поля")
            date, category, amount, comment = (field.strip() for field in fields)
            if not cls.is_valid_date(date) or not cls.is_valid_amount(amount):
                raise ValueError("некоректна дата або сума")
            return cls(date, category, float(amount), comment)
        except (ValueError, csv.Error) as error:
            print(f"Пропущено рядок {line.strip()!r}: {error}", file=sys.stderr)
            return None

    @classmethod
    def from_dict(cls, data):
        if not cls.is_valid_date(data["date"]) or not cls.is_valid_amount(data["amount"]):
            raise ValueError("Некоректна дата або сума у JSON.")
        return cls(data["date"], data["category"], float(data["amount"]), data.get("comment", ""))

    @classmethod
    def from_input(cls):
        data = {
            "date": input("Дата витрати YYYY-MM-DD: ").strip(),
            "category": input("Категорія: ").strip(),
            "amount": input("Сума: ").strip(),
            "comment": input("Коментар: ").strip(),
        }
        return cls.from_dict(data)

    @classmethod
    def set_currency(cls, code):
        code = code.strip().upper()
        if len(code) != 3 or not code.isascii() or not code.isalpha():
            raise ValueError("Код валюти має містити три латинські літери.")
        cls.currency = code

    def describe(self):
        return f"{self.date} {self.category}: {self.amount:.2f} {self.currency}"


def load_csv():
    expenses = []
    headers = {"date;category;amount;note", "date;category;amount;comment"}
    with (DATA / "expenses.csv").open(encoding="utf-8-sig") as file:
        for line in file:
            if not line.strip() or line.lstrip().startswith("#") or line.strip().lower() in headers:
                continue
            expense = Expense.from_csv_line(line)
            if expense is not None:
                expenses.append(expense)
    return expenses


def load_json():
    with (DATA / "expenses.json").open(encoding="utf-8") as file:
        return [Expense.from_dict(data) for data in json.load(file)]


def main():
    print("Bohdana Tsykhovych, IT-32")
    print("Дата народження:", BIRTH_DATE)
    csv_expenses = load_csv()
    json_expenses = load_json()
    print(f"CSV: {len(csv_expenses)}, JSON: {len(json_expenses)}")
    same = [vars(item) for item in csv_expenses] == [vars(item) for item in json_expenses]
    print("Однакові дані:", same)
    print("Додай свою витрату з клавіатури:")
    print(Expense.from_input().describe())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, EOFError) as error:
        raise SystemExit(f"Помилка: {error}")
