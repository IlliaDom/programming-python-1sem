import json
import sys
from datetime import datetime

NAME = "Ivan Petrenko"
GROUP = "PZ-11"


class Expense:
    currency = "UAH"   # змінна класу: спільна для всіх витрат
    count = 0          # лічильник створених обʼєктів

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        Expense.count += 1

    # --- альтернативні конструктори ---
    @classmethod
    def from_csv_line(cls, line, sep=";"):
        parts = line.strip().split(sep, 3)
        if len(parts) != 4:
            raise ValueError(f"expected 4 fields, got {len(parts)}")
        date, category, amount, comment = parts
        if not cls.is_valid_date(date):
            raise ValueError(f"invalid date: {date!r}")
        if not cls.is_valid_amount(amount):
            raise ValueError(f"invalid amount: {amount!r}")
        return cls(date, category, float(amount), comment)

    @classmethod
    def from_dict(cls, data):
        return cls(data["date"], data["category"], float(data["amount"]), data.get("comment", ""))

    @classmethod
    def from_input(cls):
        date = input("date (YYYY-MM-DD): ").strip()
        category = input("category: ").strip()
        amount = input("amount: ").strip()
        comment = input("comment: ").strip()
        return cls.from_csv_line(";".join([date, category, amount, comment]))

    # --- статичні методи-перевірки ---
    @staticmethod
    def is_valid_date(text):
        try:
            datetime.strptime(text, "%Y-%m-%d")
        except (ValueError, TypeError):
            return False
        return True

    @staticmethod
    def is_valid_amount(value):
        try:
            return float(value) > 0
        except (ValueError, TypeError):
            return False

    # --- метод класу для змінної класу ---
    @classmethod
    def set_currency(cls, code):
        cls.currency = code

    def as_tuple(self):
        return (self.date, self.category, self.amount, self.comment)

    def describe(self):
        return f"{self.date} {self.category} {self.amount:.2f} {self.currency} ({self.comment})"


def load_csv(path):
    """Читає CSV з заголовком; роздільник ; або , визначається автоматично.
    Некоректні рядки пропускаються з повідомленням."""
    expenses = []
    with open(path, encoding="utf-8") as f:
        header = f.readline()
        sep = ";" if ";" in header else ","
        for number, line in enumerate(f, start=2):
            if not line.strip():
                continue
            try:
                expenses.append(Expense.from_csv_line(line, sep))
            except ValueError as e:
                print(f"line {number} skipped: {e}")
    return expenses


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return [Expense.from_dict(item) for item in json.load(f)]


if __name__ == "__main__":
    print(f"{NAME}, {GROUP}")

    expense = Expense.from_csv_line("2026-09-21;food;85.50;lunch")
    print(expense.category, expense.amount)

    from_csv = load_csv("data/expenses.csv")
    from_json = load_json("data/expenses.json")
    print(f"from csv:  {len(from_csv)}")
    print(f"from json: {len(from_json)}")
    same = [a.as_tuple() for a in from_csv] == [b.as_tuple() for b in from_json]
    print("same data:", same)

    if "--input" in sys.argv:
        try:
            print(Expense.from_input().describe())
        except ValueError as e:
            print("invalid input:", e)
