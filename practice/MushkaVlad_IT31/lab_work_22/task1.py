class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Різні валюти!")

        return Money(
            (self.cents + other.cents) / 100,
            self.currency
        )

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Різні валюти!")

        return Money(
            (self.cents - other.cents) / 100,
            self.currency
        )

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return Money(
            self.cents * number / 100,
            self.currency
        )

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.cents == other.cents
            and self.currency == other.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Різні валюти!")

        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100}, '{self.currency}')"


# Перевірка роботи класу
if __name__ == "__main__":
    a = Money(0.1)
    b = Money(0.2)

    print("Додавання:", a + b)
    print("Віднімання:", Money(10) - Money(3))
    print("Множення:", Money(10) * 2)
    print("Точне порівняння:", a + b == Money(0.3))
    print("Звичайний float:", 0.1 + 0.2 == 0.3)
    print("Представлення:", repr(a))

    try:
        print(Money(10) + Money(5, "USD"))
    except ValueError as error:
        print("Помилка:", error)
