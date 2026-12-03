
class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Different currencies")
        return Money((self.cents + other.cents) / 100, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Different currencies")
        return Money((self.cents - other.cents) / 100, self.currency)

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented
        return Money((self.cents * number) / 100, self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents == other.cents and self.currency == other.currency

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Different currencies")
        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100}, '{self.currency}')"


a = Money(0.1)
b = Money(0.2)
c = Money(0.3)

print("Додавання:", a + b)
print("Віднімання:", b - a)
print("Множення:", a * 3)
print("Порівняння:", a + b == c)
print("Менше:", a < b)
print("Представлення:", repr(a))
print("Float:", 0.1 + 0.2 == 0.3)
