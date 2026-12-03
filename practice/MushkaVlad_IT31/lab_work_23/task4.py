import sys

from task2 import (
    load_expenses,
    CsvExporter,
    JsonExporter,
    TxtExporter
)
from task3 import HtmlExporter


def main():
    exporters = {
        "csv": CsvExporter(),
        "json": JsonExporter(),
        "txt": TxtExporter(),
        "html": HtmlExporter()
    }

    if len(sys.argv) != 2:
        print("Вкажіть формат: csv, json, txt або html")
        return 2

    format_name = sys.argv[1].lower()

    if format_name not in exporters:
        available = ", ".join(exporters.keys())
        print(f"Невідомий формат. Доступні: {available}")
        return 2

    expenses = load_expenses()
    exporter = exporters[format_name]

    filename = exporter.target("user_report")
    exporter.export(expenses, filename)

    print(f"saved: {filename} ({len(expenses)} records)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
