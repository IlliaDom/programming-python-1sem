# Завдання 3. Колекція витрат і спеціальні методи
from task1 import Money
from task2 import load_expenses


class ExpenseBook:
    def __init__(self, expenses=()):
        self.expenses = list(expenses)

    def total(self):
        return sum((item["amount"] for item in self.expenses), Money(0))

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(item["category"] == category for item in self.expenses)

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self.expenses + other.expenses)

    def __str__(self):
        return f"ExpenseBook: {len(self)} записів, разом {self.total()}"

    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return budget < self.total()


def main():
    print("Bohdana Tsykhovych, IT-32")
    records = load_expenses()
    first = ExpenseBook(item for item in records if item["date"].day <= 15)
    second = ExpenseBook(item for item in records if item["date"].day > 15)
    book = first + second
    print("Перша половина місяця:", len(first))
    print("Друга половина місяця:", len(second))
    print(book)
    print("Сума довжин збігається:", len(book) == len(first) + len(second))
    print("'food' in book:", "food" in book)
    if book:
        print("book[0]:", book[0]["category"], book[0]["amount"])
    for expense in book:
        print(f"{expense['date']:%d.%m.%Y} {expense['category']} {expense['amount']}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Помилка: {error}")
