# Завдання 1. Money: сума в цілих копійках
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


class Money:
    def __init__(self, amount, currency="UAH"):
        try:
            value = Decimal(str(amount))
            if not value.is_finite():
                raise ValueError("Сума має бути скінченною.")
            self.cents = int((value * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))
        except InvalidOperation as error:
            raise ValueError("Некоректна сума.") from error
        self.currency = currency

    @classmethod
    def from_cents(cls, cents, currency):
        return cls(Decimal(cents) / 100, currency)

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("different currencies")
        return Money.from_cents(self.cents + other.cents, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("different currencies")
        return Money.from_cents(self.cents - other.cents, self.currency)

    def __mul__(self, number):
        if not isinstance(number, (int, float, Decimal)) or isinstance(number, bool):
            return NotImplemented
        return Money(Decimal(self.cents) / 100 * Decimal(str(number)), self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.currency == other.currency and self.cents == other.cents

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("different currencies")
        return self.cents < other.cents

    def __str__(self):
        return f"{Decimal(self.cents) / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money('{Decimal(self.cents) / 100:.2f}', {self.currency!r})"


def main():
    print("Bohdana Tsykhovych, IT-32")
    print("Money(0.1) + Money(0.2):", Money("0.1") + Money("0.2"))
    print("Money equality:", Money("0.1") + Money("0.2") == Money("0.3"))
    print("float equality:", 0.1 + 0.2 == 0.3)
    print("Віднімання:", Money(100) - Money("25.50"))
    print("Множення:", Money("25.50") * 3)
    print("Порівняння:", Money(10) < Money(20))
    print("repr:", repr(Money("25.50")))
    try:
        print(Money(10) + Money(10, "USD"))
    except ValueError as error:
        print(f"ValueError: {error}")


if __name__ == "__main__":
    main()
