from pathlib import Path
from datetime import datetime

print("Oleksandr Romaniuk, IT-31")

class Expense:
    currency = "UAH"
    count = 0
    
    def __init__(self, date, category, amount, comment=""):             
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment

        Expense.count += 1 
        
    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line.strip().split(";")

        if not cls.is_valid_date(date):
            print("Date format is incorrect. It must be in YYYY-MM-DD format. Skipped 1 line")
            return
        elif not cls.is_valid_amount(amount):
            print("Amount is incorrect. It must be integer or float. Skipped 1 line")
            return

        return cls(date, category, float(amount), comment)

    @classmethod
    def from_dict(cls, data):
        date, category, amount, comment = data.values()
        return cls(date, category, float(amount), comment)

    @classmethod
    def from_input(cls):
        entered_data = input("Enter data, category, amount, comment each separeted with comma and no change in order: ")
        date, category, amount, comment = entered_data.strip().split(",")
        print(date.strip(), category.strip(), float(amount.strip()), comment.strip())
        return cls(date.strip(), category.strip(), float(amount.strip()), comment.strip())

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
            float(value)

            if float(value) < 0:
                return False    
                    
            return True
        except ValueError:
            return False

if __name__ == "__main__":
    # Expense.set_currency("USD")
    
    with open(Path("data/expenses.csv"), "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.startswith("#") or line.strip() == "":
                continue

            expense = Expense.from_csv_line(line)

            if expense:
                print(expense.category, expense.amount, expense.currency)

    print("Objects:", Expense.count)