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

    @staticmethod
    def is_valid_date(value):
        try:
            datetime.strptime(value, "%Y-%m-%d")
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

        if not cls.is_valid_date(date):
            return None

        if not cls.is_valid_amount(amount):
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
    def set_currency(cls, code):
        cls.currency = code

    def __str__(self):
        return f"{self.date} | {self.category} | {self.amount:.2f} {self.currency}"
