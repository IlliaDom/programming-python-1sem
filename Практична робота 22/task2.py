import csv
from datetime import date
from task1 import Money

def load_expenses(path="data/expenses.csv"):
    with open(path, encoding="utf-8", newline="") as f:
        return [
            (date.fromisoformat(r["date"]), r["category"], Money(float(r["amount"])))
            for r in csv.DictReader(f)
        ]

if __name__ == "__main__":
    items = [m for _, _, m in load_expenses()]
    print(sorted(items))                
    total = sum(items, Money(0))
    print("Разом:", total)              

    try:
        Money(10) + 5
    except TypeError as e:
        print("TypeError:", e)