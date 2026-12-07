from datetime import date
from task1 import Money
from task2 import load_expenses

class ExpenseBook:
    def __init__(self, expenses=None):
        self._items = list(expenses or [])  
    def __len__(self):
        return len(self._items)

    def __contains__(self, category):
        return any(c == category for _, c, _ in self._items)

    def __iter__(self):
        return iter(self._items)

    def __getitem__(self, i):
        if isinstance(i, slice):
            return ExpenseBook(self._items[i])
        return self._items[i]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self._items + other._items)

    def total(self):
        return sum((m for _, _, m in self._items), Money(0))

    def __str__(self):
        return f"ExpenseBook: {len(self)} витрат, разом {self.total()}"

    # --- Завдання 4: порівняння з бюджетом ---
    def _cmp(self, other):
        return self.total() if isinstance(other, Money) else None

    def __gt__(self, other):
        t = self._cmp(other)
        return NotImplemented if t is None else other < t

    def __lt__(self, other):
        t = self._cmp(other)
        return NotImplemented if t is None else t < other

    def __ge__(self, other):
        t = self._cmp(other)
        return NotImplemented if t is None else not (t < other)

    def __le__(self, other):
        t = self._cmp(other)
        return NotImplemented if t is None else not (other < t)


if __name__ == "__main__":
    data = load_expenses()
    first = ExpenseBook(e for e in data if e[0].day <= 15)
    second = ExpenseBook(e for e in data if e[0].day > 15)
    merged = first + second

    print(first); print(second); print(merged)
    print(len(merged) == len(first) + len(second))   # True
    print("food" in merged, merged[0])
    for d, cat, m in merged:
        print(d, cat, m)