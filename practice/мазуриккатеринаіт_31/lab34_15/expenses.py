"""Функції для роботи з журналом витрат."""
import csv
import math
from pathlib import Path


def parse_line(line):
    """Перетвори один рядок CSV на словник витрат."""
    try:
        fields = next(csv.reader([line], delimiter=";", strict=True))
    except csv.Error as exc:
        raise ValueError("Некоректний формат рядка CSV") from exc

    if len(fields) != 4:
        raise ValueError("Рядок має містити чотири поля.")

    date, category, amount_text, comment = (field.strip() for field in fields)
    try:
        amount = float(amount_text)
    except ValueError as exc:
        raise ValueError("Сума має бути числом.") from exc
    if not math.isfinite(amount):
        raise ValueError("Сума має бути скінченною.")

    return {"date": date, "category": category, "amount": amount, "comment": comment}


def total_by_category(records):
    """Підсумуй витрати за категоріями та округли до сотих."""
    amounts_by_category = {}
    for record in records:
        amounts_by_category.setdefault(record["category"], []).append(record["amount"])

    return {category: round(math.fsum(amounts), 2)
            for category, amounts in amounts_by_category.items()}


def load_expenses(path):
    """Завантаж записи, пропустивши заголовок, коментарі й порожні рядки."""
    records = []
    headers = {"date;category;amount;comment", "date;category;amount;note"}
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if not records and line.lower() in headers:
                continue
            records.append(parse_line(line))
    return records
