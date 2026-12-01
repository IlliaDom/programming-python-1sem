import csv
import html
import json
from abc import ABC, abstractmethod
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
    def extension(self):
        return "csv"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["date", "category", "amount", "comment"])
            writer.writeheader()
            for e in expenses:
                writer.writerow(e.as_dict())


class JsonExporter(Exporter):
    def extension(self):
        return "json"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump([e.as_dict() for e in expenses], f, indent=2, ensure_ascii=False)


class TxtExporter(Exporter):
    def extension(self):
        return "txt"

    def export(self, expenses, path):
        header = f"{'date':<12}{'category':<12}{'amount':>10}  comment"
        lines = [header, "-" * len(header)]
        for e in expenses:
            lines.append(f"{e.date:<12}{e.category:<12}{e.amount:>10.2f}  {e.comment}")
        lines.append("-" * len(header))
        lines.append(f"{'total':<24}{sum(e.amount for e in expenses):>10.2f}")
        Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


class HtmlExporter(Exporter):
    def extension(self):
        return "html"

    def export(self, expenses, path):
        rows = "\n".join(
            "    <tr><td>{}</td><td>{}</td><td class=\"num\">{:.2f}</td><td>{}</td></tr>".format(
                html.escape(e.date), html.escape(e.category), e.amount, html.escape(e.comment)
            )
            for e in expenses
        )
        total = sum(e.amount for e in expenses)
        page = f"""<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <title>Expenses report</title>
  <style>
    body {{ font-family: sans-serif; margin: 2rem; }}
    table {{ border-collapse: collapse; }}
    th, td {{ border: 1px solid #999; padding: 4px 10px; }}
    th {{ background: #eee; }}
    .num {{ text-align: right; }}
  </style>
</head>
<body>
  <h1>Expenses report</h1>
  <table>
    <tr><th>date</th><th>category</th><th>amount</th><th>comment</th></tr>
{rows}
    <tr><th colspan="2">total</th><th class="num">{total:.2f}</th><th></th></tr>
  </table>
</body>
</html>
"""
        Path(path).write_text(page, encoding="utf-8")
