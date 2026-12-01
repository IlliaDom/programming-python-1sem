from exporters import CsvExporter, JsonExporter, TxtExporter
from expense import load_expenses

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

expenses = load_expenses("data/expenses.csv")

for exporter in (CsvExporter(), JsonExporter(), TxtExporter()):
    path = exporter.target("report")
    exporter.export(expenses, path)       # без перевірки типу експортера
    print(f"saved: {path} ({len(expenses)} records)")
