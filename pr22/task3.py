from task1 import Money


class ExpenseBook:
    def __init__(self, expenses):
        self.expenses = list(expenses)

    def total(self):
        result = Money(0)
        for expense in self.expenses:
            result = result + expense["amount"]
        return result

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        for expense in self.expenses:
            if expense["category"] == category:
                return True
        return False

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self.expenses + other.expenses)

    def __str__(self):
        return f"Витрат: {len(self)}, загальна сума: {self.total()}"


def load_expenses():
    expenses = []
    with open("data/expenses.csv", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue
            date, category, amount, note = line.split(";")
            expenses.append({
                "date": date,
                "category": category,
                "amount": Money(float(amount)),
            })
    return expenses


if __name__ == "__main__":
    first = []
    second = []
    for expense in load_expenses():
        day = int(expense["date"].split("-")[2])
        # усі витрати за 06-12 число, тому ділимо цей період навпіл
        if day <= 9:
            first.append(expense)
        else:
            second.append(expense)

    book1 = ExpenseBook(first)
    book2 = ExpenseBook(second)
    book = book1 + book2

    print("Перша половина:", book1)
    print("Друга половина:", book2)
    print("Разом:", book)
    print("len:", len(book), "=", len(book1), "+", len(book2))
    print("food є:", "food" in book)
    print("Перша витрата:", book[0]["date"], book[0]["category"], book[0]["amount"])
    for expense in book:
        print(expense["date"], expense["category"], expense["amount"])
