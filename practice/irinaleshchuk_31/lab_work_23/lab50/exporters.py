
from abc import ABC, abstractmethod
from pathlib import Path
import csv
import json


class Exporter(ABC):

    @abstractmethod
    def export(self, expenses, path):
        pass

    def target(self, name):
        return Path(f"{name}.{self.extension()}")

    @abstractmethod
    def extension(self):
        pass


class CsvExporter(Exporter):

    def extension(self):
        return "csv"

    def export(self, expenses, path):
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=expenses[0].keys()
            )
            writer.writeheader()
            writer.writerows(expenses)


class JsonExporter(Exporter):

    def extension(self):
        return "json"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(expenses, file, ensure_ascii=False, indent=4)


class TxtExporter(Exporter):

    def extension(self):
        return "txt"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            for expense in expenses:
                file.write(
                    " | ".join(str(value) for value in expense.values()) + "\n"
                )


class HtmlExporter(Exporter):

    def extension(self):
        return "html"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write("<html><head><meta charset='UTF-8'></head><body>")
            file.write("<h1>Лещук Ірина, IT-31</h1>")
            file.write("<table border='1'>")

            file.write("<tr>")
            for key in expenses[0].keys():
                file.write(f"<th>{key}</th>")
            file.write("</tr>")

            for expense in expenses:
                file.write("<tr>")
                for value in expense.values():
                    file.write(f"<td>{value}</td>")
                file.write("</tr>")

            file.write("</table></body></html>")
