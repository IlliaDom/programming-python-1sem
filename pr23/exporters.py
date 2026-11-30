import csv
import json
from abc import ABC, abstractmethod
from html import escape
from pathlib import Path


class Exporter(ABC):
    @abstractmethod
    def export(self, expenses, path):
        """Write expenses to the file at path."""

    def target(self, name):
        return Path(f"{name}.{self.extension()}")

    @abstractmethod
    def extension(self):
        """Return file extension without dot."""


class CsvExporter(Exporter):
    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "comment"])
            for e in expenses:
                writer.writerow([e.date, e.category, f"{e.amount:.2f}", e.comment])

    def extension(self):
        return "csv"


class JsonExporter(Exporter):
    def export(self, expenses, path):
        data = []
        for e in expenses:
            data.append({
                "date": e.date,
                "category": e.category,
                "amount": e.amount,
                "comment": e.comment,
            })
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def extension(self):
        return "json"


class TxtExporter(Exporter):
    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write(f"{'date':<12}{'category':<12}{'amount':>9}  comment\n")
            for e in expenses:
                file.write(f"{e.date:<12}{e.category:<12}{e.amount:>9.2f}  {e.comment}\n")

    def extension(self):
        return "txt"


class HtmlExporter(Exporter):
    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write('<!DOCTYPE html>\n<html>\n<head><meta charset="utf-8">')
            file.write("<title>Expenses</title></head>\n<body>\n")
            file.write('<table border="1">\n')
            file.write("<tr><th>date</th><th>category</th><th>amount</th><th>comment</th></tr>\n")
            for e in expenses:
                file.write(f"<tr><td>{escape(e.date)}</td><td>{escape(e.category)}</td>"
                           f"<td>{e.amount:.2f}</td><td>{escape(e.comment)}</td></tr>\n")
            file.write("</table>\n</body>\n</html>\n")

    def extension(self):
        return "html"
