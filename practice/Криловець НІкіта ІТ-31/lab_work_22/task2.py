import csv
from task1 import Money


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")

    items = []

    with open("data/expenses.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#") or row[0] == "date":
                continue

            if len(row) < 3:
                continue

            try:
                amount = float(row[2].replace(",", "."))
                items.append(Money(amount))
            except ValueError:
                print("Некоректний рядок:", row)

    sorted_items = sorted(items)

    print("\nВитрати за зростанням:")
    for item in sorted_items:
        print(item)

    total = sum(items, Money(0))

    print("\nЗагальна сума витрат:", total)
    print("Кількість витрат:", len(items))

    print("\nПеревірка Money(10) + 5:")

    try:
        print(Money(10) + 5)
    except TypeError as error:
        print("Помилка:", error)
