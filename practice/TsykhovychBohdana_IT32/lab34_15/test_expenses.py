from pathlib import Path

import pytest

from expenses import load_expenses, parse_line, total_by_category

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"

FILE_CASES = [
    pytest.param('2026-10-04;coffee;85.00;coffee', 'coffee', 85.0, id="row-1"),
    pytest.param('2026-10-04;food;200.00;groceries', 'food', 200.0, id="row-2"),
    pytest.param('2026-10-05;cafe;180.00;pizza', 'cafe', 180.0, id="row-3"),
    pytest.param('2026-10-05;transport;40.00;bus', 'transport', 40.0, id="row-4"),
    pytest.param('2026-10-06;coffee;90.00;cappuccino', 'coffee', 90.0, id="row-5"),
]
EXPECTED_TOTALS = {'coffee': 305.0, 'food': 760.0, 'cafe': 430.0, 'transport': 40.0, 'shopping': 520.0}


# Завдання 2. Перші тести з assert
def test_parse_line_valid():
    record = parse_line("2026-09-21;food;85.50;lunch")
    assert record == {
        "date": "2026-09-21",
        "category": "food",
        "amount": 85.5,
        "comment": "lunch",
    }
    assert isinstance(record["amount"], float)


def test_parse_line_strips_extra_spaces():
    record = parse_line(" 2026-09-22 ; transport ; 20.00 ; bus ")
    assert record["date"] == "2026-09-22"
    assert record["category"] == "transport"
    assert record["comment"] == "bus"


def test_parse_line_accepts_empty_comment():
    record = parse_line("2026-09-22;food;0;")
    assert record["amount"] == 0.0
    assert record["comment"] == ""


# Завдання 3. Перевірка винятків
def test_parse_line_bad_field_count():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;85.50")


def test_parse_line_bad_amount():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;abc;lunch")


# Завдання 4. П’ять рядків із файла витрат
@pytest.mark.parametrize("line, expected_category, expected_amount", FILE_CASES)
def test_parse_line_from_file(line, expected_category, expected_amount):
    record = parse_line(line)
    assert record["category"] == expected_category
    assert record["amount"] == expected_amount


# Завдання 5. Тимчасовий і наявний файли витрат
def test_totals_from_temporary_file(tmp_path):
    path = tmp_path / "expenses.csv"
    path.write_text(
        "# date;category;amount;comment\n"
        "2026-09-21;food;85.50;lunch\n"
        "\n"
        "2026-09-22;food;14.50;coffee\n"
        "2026-09-22;transport;9.239;bus\n"
        "2026-09-22;transport;0.006;ticket\n",
        encoding="utf-8",
    )
    records = load_expenses(path)
    assert len(records) == 4
    assert total_by_category(records) == {"food": 100.0, "transport": 9.25}


def test_totals_from_expenses_csv():
    assert total_by_category(load_expenses(DATA_FILE)) == EXPECTED_TOTALS
