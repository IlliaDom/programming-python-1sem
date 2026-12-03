import sys
from pathlib import Path

from exporters import CsvExporter, JsonExporter, TxtExporter
from task3 import HtmlExporter
from task2 import load_expenses


if __name__ == "__main__":
    print("Nikita Krilovets, IT-31")

    exporters = {
        "csv": CsvExporter(),
        "json": JsonExporter(),
        "txt": TxtExporter(),
        "html": HtmlExporter()
    }

    if len(sys.argv) != 2:
        print("Вкажіть формат: csv, json, txt або html")
        sys.exit(2)

    format_name = sys.argv[1].lower()

    if format_name not in exporters:
        print("Невідомий формат!")
        print("Доступні формати:", ", ".join(exporters.keys()))
        sys.exit(2)

    expenses = load_expenses()

    reports_dir = Path(__file__).parent / "reports"
    reports_dir.mkdir(exist_ok=True)

    exporter = exporters[format_name]
    path = reports_dir / exporter.target("report").name

    exporter.export(expenses, path)

    print(f"saved: {path.name} ({len(expenses)} records)")
