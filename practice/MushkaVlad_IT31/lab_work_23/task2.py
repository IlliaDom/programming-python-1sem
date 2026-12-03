import csv
import json
from pathlib import Path

from expense import Expense
from exporters import Exporter


class CsvExporter(Exporter):
    def extension(self):
        return "csv"

    def export(self, expenses, path):
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["date", "category", "amount", "comment"])

            for expense in expenses:
                writer.writerow([
                    expense.date,
                    expense.category,
                    expense.amount,
                    expense.comment
                ])


class JsonExporter(Exporter):
    def extension(self):
        return "json"

    def export(self, expenses, path):
        data = [
            {
                "date": expense.date,
                "category": expense.category,
                "amount": expense.amount,
                "comment": expense.comment
            }
            for expense in expenses
        ]

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)


class TxtExporter(Exporter):
    def extension(self):
        return "txt"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write(
                f"{'Дата':<12} {'Категорія':<18} "
                f"{'Сума':>10} {'Коментар'}\n"
            )
            file.write("-" * 60 + "\n")

            for expense in expenses:
                file.write(
                    f"{expense.date:<12} "
                    f"{expense.category:<18} "
                    f"{expense.amount:>10.2f} "
                    f"{expense.comment}\n"
                )


def load_expenses():
    expenses = []
    path = Path(__file__).parent / "data" / "expenses.csv"

    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip() or line.startswith("#"):
                continue

            expense = Expense.from_csv_line(line)

            if expense:
                expenses.append(expense)

    return expenses


if __name__ == "__main__":
    expenses = load_expenses()

    exporters = [
        CsvExporter(),
        JsonExporter(),
        TxtExporter()
    ]

    for exporter in exporters:
        filename = exporter.target("report")
        exporter.export(expenses, filename)
        print(f"saved: {filename} ({len(expenses)} records)")