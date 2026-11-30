from task1 import Money

items = []
with open("data/expenses.csv", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line == "" or line.startswith("#"):
            continue
        date, category, amount, note = line.split(";")
        items.append(Money(float(amount)))

print("Відсортовані витрати:")
for item in sorted(items):
    print(item)

# Money(0) - початкове значення. Без нього sum() почне з числа 0,
# а 0 + Money дає TypeError.
total = sum(items, Money(0))
print("Загальна сума:", total)

try:
    Money(10) + 5
except TypeError as error:
    print("TypeError:", error)
