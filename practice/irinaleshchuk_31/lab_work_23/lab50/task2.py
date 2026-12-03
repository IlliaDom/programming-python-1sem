import csv
from exporters import CsvExporter, JsonExporter, TxtExporter


print("Лещук Ірина, IT-31")


with open("data/expenses.csv", "r", encoding="utf-8") as file:
    expenses = list(csv.DictReader(file))


exporters = [
    CsvExporter(),
    JsonExporter(),
    TxtExporter()
]


for exporter in exporters:
    path = exporter.target("report")
    exporter.export(expenses, path)
    print(f"saved: {path} ({len(expenses)} records)")