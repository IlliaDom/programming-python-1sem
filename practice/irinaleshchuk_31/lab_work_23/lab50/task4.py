import csv
import sys

from exporters import (
    CsvExporter,
    JsonExporter,
    TxtExporter,
    HtmlExporter
)


print("Лещук Ірина, IT-31")

exporters = {
    "csv": CsvExporter(),
    "json": JsonExporter(),
    "txt": TxtExporter(),
    "html": HtmlExporter()
}


if len(sys.argv) < 2 or sys.argv[1] not in exporters:
    print("Available formats:", ", ".join(exporters.keys()))
    sys.exit(2)


format_name = sys.argv[1]

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    expenses = list(csv.DictReader(file))


exporter = exporters[format_name]
path = exporter.target("report")
exporter.export(expenses, path)

print(f"saved: {path} ({len(expenses)} records)")