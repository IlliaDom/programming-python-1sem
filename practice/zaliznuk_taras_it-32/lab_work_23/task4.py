import sys

from exporters import CsvExporter, HtmlExporter, JsonExporter, TxtExporter
from expense import load_expenses

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

# Новий формат = новий клас + один рядок тут
EXPORTERS = {
    "csv": CsvExporter(),
    "json": JsonExporter(),
    "txt": TxtExporter(),
    "html": HtmlExporter(),
}

print(f"{NAME}, {GROUP}")

fmt = sys.argv[1].lower() if len(sys.argv) > 1 else ""
exporter = EXPORTERS.get(fmt)
if exporter is None:
    print(f"unknown format: {fmt!r}. available: {', '.join(sorted(EXPORTERS))}", file=sys.stderr)
    sys.exit(2)

expenses = load_expenses("data/expenses.csv")
path = exporter.target("report")
exporter.export(expenses, path)
print(f"saved: {path} ({len(expenses)} records)")
