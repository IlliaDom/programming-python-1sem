import csv
from pathlib import Path

from expense import Expense
from exporters import CsvExporter, JsonExporter, TxtExporter


BASE_DIR = Path(__file__).parent


def load_expenses():
    expenses = []

    with open(BASE_DIR / "data" / "expenses.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row or row[0].startswith("#") or row[0].lower() == "date":
                continue

            try:
                if len(row) < 3:
                    continue

                comment = row[3] if len(row) > 3 else ""

                expenses.append(
                    Expense(row[0], row[1], row[2], comment)
                )
            except (ValueError, IndexError):
                print("Некоректний рядок:", row)

    return expenses


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")

    expenses = load_expenses()

    exporters = [
        CsvExporter(),
        JsonExporter(),
        TxtExporter()
    ]

    reports_dir = BASE_DIR / "reports"
    reports_dir.mkdir(exist_ok=True)

    for exporter in exporters:
        path = reports_dir / exporter.target("report").name

        exporter.export(expenses, path)

        print(f"saved: {path.name} ({len(expenses)} records)")
