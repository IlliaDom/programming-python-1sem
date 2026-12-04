# Завдання 4. Додавання нового виду без зміни циклу
import csv

from task3 import Expense, choose_record, load_records, print_monthly_total, read_expenses


class YearlyExpense(Expense):
    def monthly_cost(self):
        return super().monthly_cost() / 12


def main():
    print("Bohdana Tsykhovych, IT-32")
    expenses = read_expenses()
    print("Додай річну витрату з CSV, де сума є повною ціною за рік.")
    record = choose_record(load_records(), "Номер річної витрати: ")
    expenses.append(YearlyExpense(*record))
    print_monthly_total(expenses)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError, csv.Error) as error:
        raise SystemExit(f"Помилка: {error}")
