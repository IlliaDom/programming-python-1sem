from pathlib import Path
from functools import total_ordering

@total_ordering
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

@total_ordering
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

    def __eq__(self, other):
        return sum([item['amount'] for item in self.expenses], Money(0)) == other

    def __lt__(self, other):
        return sum([item['amount'] for item in self.expenses], Money(0)) < other


if __name__ == "__main__":
    print("Oleksandr Romaniuk, IT-31")
    
    expenses = []

    with open(Path("data/expenses.csv"), "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.startswith("#") or line.strip() == "":
                continue

            record_date, category, amount, note = line.split(";")

            expenses.append({
                "date": record_date,
                "category": category,
                "amount": Money(float(amount)),
                "note": note
            })

    book = ExpenseBook(expenses)

    print("Is expenses exceed budget:", book > Money(6800))