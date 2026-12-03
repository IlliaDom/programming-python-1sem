from pathlib import Path
from html import escape
from expense import Expense
from exporters import Exporter


# Незавершений клас для перевірки помилки
class IncompleteHtmlExporter(Exporter):
    def extension(self):
        return "html"


# Повністю реалізований HTML-експортер
class HtmlExporter(Exporter):
    def extension(self):
        return "html"

    def export(self, expenses, path):
        rows = ""

        for expense in expenses:
            rows += (
                "<tr>"
                f"<td>{escape(expense.date)}</td>"
                f"<td>{escape(expense.category)}</td>"
                f"<td>{expense.amount:.2f}</td>"
                f"<td>{escape(expense.comment)}</td>"
                "</tr>\n"
            )

        html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<title>Звіт витрат</title>
<style>
body {{ font-family: Arial; margin: 30px; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #999; padding: 8px; text-align: left; }}
th {{ background: #eee; }}
</style>
</head>
<body>
<h1>Звіт витрат</h1>
<table>
<tr>
<th>Дата</th>
<th>Категорія</th>
<th>Сума</th>
<th>Коментар</th>
</tr>
{rows}
</table>
</body>
</html>"""

        Path(path).write_text(html, encoding="utf-8")


def load_expenses():
    expenses = []
    path = Path(__file__).parent / "data" / "expenses.csv"

    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip() or line.startswith("#"):
                continue

            expense = Expense.from_csv_line(line)

            if expense:
                expenses.append(expense)

    return expenses


# Демонстрація роботи
if __name__ == "__main__":
    try:
        IncompleteHtmlExporter()
    except TypeError as error:
        print("Помилка незавершеної реалізації:", error)

    expenses = load_expenses()
    exporter = HtmlExporter()
    filename = exporter.target("report")
    exporter.export(expenses, filename)

    print(f"saved: {filename} ({len(expenses)} records)")