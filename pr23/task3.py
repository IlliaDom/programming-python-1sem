from expense import load_expenses
from exporters import Exporter, HtmlExporter


# незавершена реалізація: є тільки extension()
class UnfinishedHtmlExporter(Exporter):
    def extension(self):
        return "html"


try:
    UnfinishedHtmlExporter()
except TypeError as error:
    print("error:", error)

# HtmlExporter з exporters.py вже має export()
expenses = load_expenses()
exporter = HtmlExporter()
path = exporter.target("report")
exporter.export(expenses, path)
print(f"saved: {path} ({len(expenses)} records)")
