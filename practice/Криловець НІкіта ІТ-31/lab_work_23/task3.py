from pathlib import Path

from exporters import Exporter
from task2 import load_expenses


class IncompleteHtmlExporter(Exporter):
    def extension(self):
        return "html"


print("Nikita Krilovets, IT-31")

try:
    incomplete = IncompleteHtmlExporter()
except TypeError as error:
    print("\nПомилка незавершеного класу:")
    print(error)


class HtmlExporter(Exporter):
    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write("""
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <title>Звіт витрат</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 30px;
        }

        table {
            border-collapse: collapse;
            width: 100%;
        }

        th, td {
            border: 1px solid #ccc;
            padding: 10px;
            text-align: left;
        }

        th {
            background-color: #eeeeee;
        }
    </style>
</head>
<body>
    <h1>Nikita Krilovets, IT-31</h1>
    <h2>Звіт витрат</h2>
    <table>
        <tr>
            <th>Дата</th>
            <th>Категорія</th>
            <th>Сума</th>
            <th>Коментар</th>
        </tr>
""")

            for expense in expenses:
                file.write(f"""
        <tr>
            <td>{expense.date}</td>
            <td>{expense.category}</td>
            <td>{expense.amount:.2f} UAH</td>
            <td>{expense.comment}</td>
        </tr>
""")

            file.write("""
    </table>
</body>
</html>
""")

    def extension(self):
        return "html"


if __name__ == "__main__":
    expenses = load_expenses()

    reports_dir = Path(__file__).parent / "reports"
    reports_dir.mkdir(exist_ok=True)

    exporter = HtmlExporter()
    path = reports_dir / exporter.target("report").name

    exporter.export(expenses, path)

    print(f"\nsaved: {path.name} ({len(expenses)} records)")
