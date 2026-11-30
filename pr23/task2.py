from expense import load_expenses
from exporters import CsvExporter, JsonExporter, TxtExporter

print("Nazarii Mischuk, IT-32")
expenses = load_expenses()

for exporter in [CsvExporter(), JsonExporter(), TxtExporter()]:
    path = exporter.target("report")
    exporter.export(expenses, path)
    print(f"saved: {path} ({len(expenses)} records)")
