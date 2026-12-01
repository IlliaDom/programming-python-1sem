from functools import total_ordering


@total_ordering
class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)   # зберігаємо цілі копійки
        self.currency = currency

    @classmethod
    def from_cents(cls, cents, currency="UAH"):
        money = cls(0, currency)
        money.cents = cents
        return money

    def _check(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money.from_cents(self.cents + other.cents, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money.from_cents(self.cents - other.cents, self.currency)

    def __mul__(self, factor):
        if not isinstance(factor, (int, float)) or isinstance(factor, bool):
            return NotImplemented
        return Money.from_cents(round(self.cents * factor), self.currency)

    __rmul__ = __mul__   # дозволяє 3 * Money(10)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents == other.cents and self.currency == other.currency

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return self.cents < other.cents

    def __hash__(self):
        return hash((self.cents, self.currency))

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100:.2f}, {self.currency!r})"


if __name__ == "__main__":
    NAME = "Ivan Petrenko"
    GROUP = "PZ-11"
    print(f"{NAME}, {GROUP}")

    print(Money(0.1) + Money(0.2))
    print("float: 0.1 + 0.2 == 0.3 ->", 0.1 + 0.2 == 0.3)
    print("Money: Money(0.1) + Money(0.2) == Money(0.3) ->", Money(0.1) + Money(0.2) == Money(0.3))

    a, b = Money(100), Money(35.5)
    print("a - b =", a - b)
    print("a * 3 =", a * 3)
    print("3 * a =", 3 * a)
    print("repr:", repr(a))
    print("a < b:", a < b, "| a > b:", a > b)

    try:
        Money(10, "UAH") + Money(10, "USD")
    except ValueError as e:
        print("ValueError:", e)
