import csv
import json
from abc import ABC, abstractmethod
from pathlib import Path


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
    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, delimiter=";")

            writer.writerow(["date", "category", "amount", "comment"])

            for expense in expenses:
                writer.writerow([
                    expense.date,
                    expense.category,
                    f"{expense.amount:.2f}",
                    expense.comment
                ])

    def extension(self):
        return "csv"


class JsonExporter(Exporter):
    def export(self, expenses, path):
        data = []

        for expense in expenses:
            data.append({
                "date": expense.date,
                "category": expense.category,
                "amount": expense.amount,
                "comment": expense.comment
            })

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def extension(self):
        return "json"


class TxtExporter(Exporter):
    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write(
                f"{'Дата':<14} {'Категорія':<25} {'Сума':>12} {'Коментар'}\n"
            )
            file.write("-" * 75 + "\n")

            for expense in expenses:
                file.write(
                    f"{expense.date:<14} "
                    f"{expense.category:<25} "
                    f"{expense.amount:>12.2f} "
                    f"{expense.comment}\n"
                )

    def extension(self):
        return "txt"


try:
    Exporter()
except TypeError as error:
    print("error:", error)
