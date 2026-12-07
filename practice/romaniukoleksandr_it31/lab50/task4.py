from abc import ABC, abstractmethod
from pathlib import Path
import json
import sys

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
    def __init__(self, file_name):
        self.file_name = file_name

    def export(self, expenses, path):
        Path(path).mkdir(exist_ok=True, parents=True)

        with open(Path(path) / self.target(self.file_name), "w", encoding="utf-8") as file:
            expenses_list = []
            
            for record in expenses:
                line = ",".join(record)
                expenses_list.append(f"{line}\n")

            file.writelines(expenses_list)

        return f"saved: {Path(path) / self.target(self.file_name)} ({len(expenses_list)} records)"

    def extension(self):
        return "csv"


class JsonExporter(Exporter):
    def __init__(self, file_name):
        self.file_name = file_name

    def export(self, expenses, path):
        Path(path).mkdir(exist_ok=True, parents=True)

        with open(Path(path) / self.target(self.file_name), "w", encoding="utf-8") as file:
            expenses_list = []
            
            for record in expenses:
                date, category, amount, note = record

                expenses_list.append({
                    "date": date,
                    "category": category,
                    "amount": float(amount),
                    "note": note
                })

            file.write(json.dumps(expenses_list, indent=2, ensure_ascii=False))

        return f"saved: {Path(path) / self.target(self.file_name)} ({len(expenses_list)} records)"

    def extension(self):
        return "json"


class TxtExporter(Exporter):
    def __init__(self, file_name):
        self.file_name = file_name

    def export(self, expenses, path):
        Path(path).mkdir(exist_ok=True, parents=True)

        with open(Path(path) / self.target(self.file_name), "w", encoding="utf-8") as file:
            expenses_list = []
            
            for record in expenses:
                date, category, amount, note = record

                expenses_list.append(f"{date:<10} {category:<15} {amount:>8} {note}\n")

            file.writelines(expenses_list)

        return f"saved: {Path(path) / self.target(self.file_name)} ({len(expenses_list)} records)"

    def extension(self):
        return "txt"


class HtmlExporter(Exporter):
    def __init__(self, file_name):
        self.file_name = file_name

    def export(self, expenses, path):
        Path(path).mkdir(exist_ok=True, parents=True)

        with open(Path(path) / self.target(self.file_name), "w", encoding="utf-8") as file:
            expenses_list = []
            
            for record in expenses:
                date, category, amount, note = record

                expenses_list.append(f"<tr><td>{date}</td><td>{category}</td><td>{amount}</td><td>{note}</td></tr>")

            file.writelines(["<!DOCTYPE html>", "<html>", "<body>", "<table>", "<thead><tr><th>date</th><th>category</th><th>amount</th><th>note</th></tr></thead>", "<tbody>", "".join(expenses_list), "</tbody>", "</table>", "</body>", "</html>"])

        return f"saved: {Path(path) / self.target(self.file_name)} ({len(expenses_list)} records)"

    def extension(self):
        return "html"


if __name__ == "__main__":
    print("Oleksandr Romaniuk, IT-31")

    expenses = []

    with open(Path("data/expenses.csv"), "r", encoding="utf-8") as file:
        for record in file.readlines():
            if record.startswith("#") or record.strip() == "":
                continue
            
            date, category, amount, note = record.strip().split(";")

            expenses.append([date, category, amount, note])

    extension_format = sys.argv[1]

    extension_dict = {
        "csv": CsvExporter("report"),
        "json": JsonExporter("report"),
        "txt": TxtExporter("report"),
        "html": HtmlExporter("report")
    }

    if extension_format in extension_dict.keys():
        exporter = extension_dict[extension_format]
        exporter.export(expenses, "reports")

        print("exported")
    else:
        print("Avaible formats:", ", ".join(extension_dict.keys()))
        sys.exit(2)