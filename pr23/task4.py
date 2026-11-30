import sys

from expense import load_expenses
from exporters import CsvExporter, HtmlExporter, JsonExporter, TxtExporter

EXPORTERS = {
    "csv": CsvExporter(),
    "json": JsonExporter(),
    "txt": TxtExporter(),
    "html": HtmlExporter(),
}

if len(sys.argv) != 2 or sys.argv[1] not in EXPORTERS:
    print("unknown format. available:", ", ".join(EXPORTERS))
    sys.exit(2)

exporter = EXPORTERS[sys.argv[1]]
expenses = load_expenses()
path = exporter.target("report")
exporter.export(expenses, path)
print(f"saved: {path} ({len(expenses)} records)")
