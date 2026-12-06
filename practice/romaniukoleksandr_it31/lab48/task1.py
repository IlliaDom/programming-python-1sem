class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    def __add__(self, other):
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

    print(f"Money(0.1) + Money(0.2) == Money(0.3): {Money(0.1) + Money(0.2) == Money(0.3)}, 0.1 + 0.2 == 0.3: {0.1 + 0.2 == 0.3}")

    print(f"Substracting: {Money(90) - Money(1)}")
    print(f"Multiplying: {Money(90) * 8}")

    print(f"Adding different currencies: {Money(90) + Money(1, 'USD')}")