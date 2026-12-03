import csv
from task1 import Money


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = Money(amount)
        self.comment = comment

    def __str__(self):
        return f"{self.date} | {self.category} | {self.amount}"


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(
            expense.category.lower() == category.lower()
            for expense in self.expenses
        )

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented

        return ExpenseBook(self.expenses + other.expenses)

    def total(self):
        return sum(
            (expense.amount for expense in self.expenses),
            Money(0)
        )

    def __str__(self):
        return (
            f"Кількість витрат: {len(self)}\n"
            f"Загальна сума: {self.total()}"
        )


def load_expenses():
    expenses = []

    with open("data/expenses.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#") or row[0] == "date":
                continue

            if len(row) < 3:
                continue

            try:
                amount = float(row[2].replace(",", "."))
                comment = row[3] if len(row) > 3 else ""

                expenses.append(
                    Expense(row[0], row[1], amount, comment)
                )
            except ValueError:
                print("Некоректний рядок:", row)

    return expenses


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")

    expenses = load_expenses()

    first_half = []
    second_half = []

    for expense in expenses:
        day = int(expense.date.split("-")[2])

        if day <= 15:
            first_half.append(expense)
        else:
            second_half.append(expense)

    book1 = ExpenseBook(first_half)
    book2 = ExpenseBook(second_half)

    print("\nПерша половина місяця:")
    print(book1)

    print("\nДруга половина місяця:")
    print(book2)

    book3 = book1 + book2

    print("\nОб'єднана книга:")
    print(book3)

    print("\nПеревірка операторів:")
    print("len(book):", len(book3))
    print("'Продукти' in book:", "Продукти" in book3)

    print("\nПерша витрата:")
    if len(book3) > 0:
        print(book3[0])

    print("\nПеребір витрат:")
    for expense in book3:
        print(expense)

    print("\nПеревірка кількості:")
    print(len(book3) == len(book1) + len(book2))
