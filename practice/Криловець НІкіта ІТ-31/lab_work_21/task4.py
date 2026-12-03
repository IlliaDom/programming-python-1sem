import csv


class Expense:
    kind = "expense"

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment

    def balance_change(self):
        return -self.amount


class Income:
    kind = "income"

    def __init__(self, source, amount):
        self.source = source
        self.amount = amount

    def balance_change(self):
        return self.amount


class Transfer:
    kind = "transfer"

    def __init__(self, amount):
        self.amount = amount

    def balance_change(self):
        return 0


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")

    transactions = []

    with open("data/expenses.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#") or row[0] == "date":
                continue

            if len(row) != 4:
                continue

            try:
                transactions.append(
                    Expense(row[0], row[1], float(row[2]), row[3])
                )
            except ValueError:
                continue

    transactions.append(Income("Стипендія", 2600))
    transactions.append(Transfer(500))

    income = sum(
        item.amount for item in transactions
        if item.kind == "income"
    )

    expenses = sum(
        item.amount for item in transactions
        if item.kind == "expense"
    )

    transfers = sum(
        item.amount for item in transactions
        if item.kind == "transfer"
    )

    balance = sum(
        item.balance_change() for item in transactions
    )

    print(f"income:    {income:8.2f}")
    print(f"expenses: {-expenses:8.2f}")
    print(f"transfers: {0:8.2f}")
    print(f"balance:   {balance:8.2f}")
