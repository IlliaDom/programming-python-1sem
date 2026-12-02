import json
from pathlib import Path

print("Oleksandr Romaniuk, IT-31")

class Expense:
    def __init__(self, date, category, amount, comment=""):             
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        
    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line.strip().split(";")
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

if __name__ == "__main__":
    csv_count = 0

    with open(Path("data/expenses.csv"), "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.startswith("#") or line.strip() == "":
                continue

            expense = Expense.from_csv_line(line)
            print(expense.category, expense.amount)

            csv_count += 1

    dict = []
    json_count = 0

    with open(Path("data/expenses.json"), "r", encoding="utf-8") as f:
        dict = json.load(f)

    for record in dict:
        dicted = Expense.from_dict(record)
        print(dicted.category, dicted.amount)

        json_count += 1

    print(f"{csv_count} {json_count} {csv_count == json_count}")

    Expense.from_input()