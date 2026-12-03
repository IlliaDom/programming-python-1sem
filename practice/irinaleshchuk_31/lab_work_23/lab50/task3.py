from exporters import Exporter, HtmlExporter


try:
    class IncompleteHtmlExporter(Exporter):

        def extension(self):
            return "html"

    IncompleteHtmlExporter()

except TypeError as error:
    print("error:", error)


import csv

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    expenses = list(csv.DictReader(file))


exporter = HtmlExporter()
path = exporter.target("report")
exporter.export(expenses, path)

print(f"saved: {path}")