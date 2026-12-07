class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    @classmethod
    def from_cents(cls, cents, currency="UAH"):
        m = cls(0, currency)
        m.cents = cents
        return m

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

    def __mul__(self, k):
        if not isinstance(k, (int, float)) or isinstance(k, bool):
            return NotImplemented
        return Money.from_cents(round(self.cents * k), self.currency)

    __rmul__ = __mul__   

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
    print(0.1 + 0.2 == 0.3)                      
    print(Money(0.1) + Money(0.2) == Money(0.3))
    print(Money(10) - Money(3.5), Money(2.5) * 3, repr(Money(1)))
    print(Money(5) < Money(7))                   
    try:
        Money(1, "UAH") + Money(1, "USD")
    except ValueError as e:
        print("ValueError:", e)