from pathlib import Path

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


if __name__ == "__main__":
    print("Oleksandr Romaniuk, IT-31")
    
    expenses = []

    with open(Path("data/expenses.csv"), "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.startswith("#") or line.strip() == "":
                continue

            _, _, amount, _ = line.split(";")

            expenses.append(Money(float(amount)))

    print(sorted(expenses))

    print(sum(expenses, Money(0)))

    print(Money(10) + 5)