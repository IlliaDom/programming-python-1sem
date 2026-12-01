import csv
from datetime import date


class Expense:
    """Клас Expense з роботи 46 (скорочена версія)."""

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment

    def as_dict(self):
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "comment": self.comment,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["date"], data["category"], float(data["amount"]), data.get("comment", ""))


def load_expenses(path):
    with open(path, encoding="utf-8", newline="") as f:
        return [Expense.from_dict(row) for row in csv.DictReader(f)]
