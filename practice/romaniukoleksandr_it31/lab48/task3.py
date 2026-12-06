from pathlib import Path
from datetime import date

class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        
        if self.currency != other.currency:
            raise ValueError("different currencies")
      
        return Money((self.cents + other.cents) / 100, self.currency)
     
    def __str__(self):        
        return f"{self.cents / 100:.2f} {self.currency}"

    def __sub__(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")
        
        return Money((self.cents - other.cents) / 100, self.currency)

    def __mul__(self, factor):
        
        return Money((self.cents * factor) / 100, self.currency)

    def __repr__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __eq__(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")

        return self.cents == other.cents

    def __lt__(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")

        return self.cents < other.cents

class ExpenseBook():
    def __init__(self, expenses):
        self.expenses = expenses

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(item["category"] == category for item in self.expenses)

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        return ExpenseBook(self.expenses + other.expenses)

    def __str__(self):
        return f"Expense has {len(self.expenses)} expenses which total is {sum([item['amount'] for item in self.expenses], Money(0))}"


if __name__ == "__main__":
    print("Oleksandr Romaniuk, IT-31")
    
    expenses_first = []
    expenses_second = []

    with open(Path("data/expenses.csv"), "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.startswith("#") or line.strip() == "":
                continue

            record_date, category, amount, note = line.split(";")

            expense_date = date.fromisoformat(record_date)

            if expense_date.day <= 15:
                expenses_first.append({
                    "date": record_date,
                    "category": category,
                    "amount": Money(float(amount)),
                    "note": note
                })
            else:
                expenses_second.append({
                    "date": record_date,
                    "category": category,
                    "amount": Money(float(amount)),
                    "note": note
                })

    book1 = ExpenseBook(expenses_first)
    book2 = ExpenseBook(expenses_second)

    print("First book:", book1)
    print("Second book:", book2)
    print("Single book:", book1 + book2)
    print("Single book length:", len(book1 + book2))