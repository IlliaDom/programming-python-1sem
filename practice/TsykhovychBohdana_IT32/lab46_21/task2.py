# Завдання 2. Статичні методи-перевірки
from task1 import BIRTH_DATE, Expense, load_csv


def main():
    print("Bohdana Tsykhovych, IT-32")
    print(f"Дата народження {BIRTH_DATE}:", Expense.is_valid_date(BIRTH_DATE))
    print("2026-02-30:", Expense.is_valid_date("2026-02-30"))
    print("Сума 85.50:", Expense.is_valid_amount("85.50"))
    print("Сума -1:", Expense.is_valid_amount(-1))
    print("Сума abc:", Expense.is_valid_amount("abc"))
    print("Коректних записів CSV:", len(load_csv()))
    for line in ("2026-02-30;food;85.50;lunch", "2026-10-04;food;abc;lunch",
                 "2026-10-04;food;85.50"):
        Expense.from_csv_line(line)


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        raise SystemExit(f"Помилка: {error}")
