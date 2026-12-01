"""Functions for working with the expenses file (no printing, only return values)."""


def parse_line(line):
    """Parse a line 'date;category;amount;comment' into a dict.

    Raises ValueError if the number of fields is wrong or the amount is not a number.
    """
    parts = line.strip().split(";")
    if len(parts) != 4:
        raise ValueError(f"expected 4 fields, got {len(parts)}")
    try:
        amount = float(parts[2])
    except ValueError:
        raise ValueError(f"bad amount '{parts[2]}'") from None
    return {
        "date": parts[0],
        "category": parts[1],
        "amount": amount,
        "comment": parts[3],
    }


def total_by_category(records):
    """Return {category: total} for a list of record dicts (rounded to 2 digits)."""
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return {category: round(total, 2) for category, total in totals.items()}


def load_expenses(path):
    """Read the file, skip comments and blank lines, return a list of record dicts."""
    records = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            records.append(parse_line(line))
    return records
