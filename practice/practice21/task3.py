from task1 import Expense, load_csv


def main():
    print("Nazar Tsos, IT-31")
    expenses = load_csv()
    print("Створено об’єктів:", Expense.count)
    print("Початкове позначення валюти:")
    for expense in expenses:
        print(expense.describe())
    Expense.set_currency("USD")
    print("Після set_currency('USD'):")
    for expense in expenses:
        print(expense.describe())
    print("Змінено позначення валюти. Числові суми збережено.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Помилка: {error}")
