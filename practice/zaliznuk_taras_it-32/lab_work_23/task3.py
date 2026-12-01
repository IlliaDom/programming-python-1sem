from exporters import Exporter, HtmlExporter
from expense import load_expenses

NAME = "Ivan Petrenko"
GROUP = "PZ-11"


class IncompleteHtmlExporter(Exporter):
    """Реалізує лише extension(); export() не реалізовано."""

    def extension(self):
        return "html"


print(f"{NAME}, {GROUP}")

try:
    IncompleteHtmlExporter()
except TypeError as error:
    print("error:", error)

# Повна реалізація HtmlExporter (exporters.py)
expenses = load_expenses("data/expenses.csv")
exporter = HtmlExporter()
path = exporter.target("report")
exporter.export(expenses, path)
print(f"saved: {path} ({len(expenses)} records)")
