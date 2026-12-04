# Завдання 4. Порівняння книги з реальним місячним бюджетом
from task1 import Money
from task2 import load_expenses
from task3 import ExpenseBook


def main():
    print("Bohdana Tsykhovych, IT-32")
    records = load_expenses()
    months = sorted({item["date"].strftime("%Y-%m") for item in records})
    print("Місяці в CSV:", ", ".join(months))
    month = input("Обери місяць YYYY-MM: ").strip()
    if month not in months:
        raise ValueError("Такого місяця немає у файлі.")
    budget = Money(input("Твій реальний місячний бюджет (грн): ").strip().replace(",", "."))
    if budget.cents < 0:
        raise ValueError("Бюджет має бути невід’ємним.")
    book = ExpenseBook(item for item in records if item["date"].strftime("%Y-%m") == month)
    print(book)
    print("Бюджет:", budget)
    print("book > budget:", book > budget)
    print("Вкладаєшся в бюджет:", not (book > budget))
    print("Бюджет мінус витрати:", budget - book.total())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError) as error:
        raise SystemExit(f"Помилка: {error}")
