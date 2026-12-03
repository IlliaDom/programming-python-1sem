from decimal import Decimal, ROUND_HALF_UP


class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = int(
            (Decimal(str(amount)) * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )
        self.currency = currency

    def check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError("Different currencies")

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)
        result = Money(0, self.currency)
        result.cents = self.cents + other.cents
        return result

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)
        result = Money(0, self.currency)
        result.cents = self.cents - other.cents
        return result

    def __mul__(self, number):
        if not isinstance(number, (int, float, Decimal)) or isinstance(number, bool):
            return NotImplemented

        result = Money(0, self.currency)
        result.cents = int(
            (Decimal(self.cents.__str__()) * Decimal(str(number))).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )
        return result

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)
        return self.cents == other.cents

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)
        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100:.2f}, '{self.currency}')"


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")

    a = Money(0.1)
    b = Money(0.2)
    c = Money(0.3)

    print("Додавання:", a + b)
    print("Віднімання:", Money(10) - Money(3))
    print("Множення:", Money(10) * 2)
    print("Порівняння:", a + b == c)

    print("Звичайний float:", 0.1 + 0.2 == 0.3)

    print("Представлення:", repr(Money(150)))

    try:
        print(Money(100) + Money(50, "USD"))
    except ValueError as error:
        print("Помилка:", error)
