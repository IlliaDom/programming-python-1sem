class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line.strip().split(";", 3)
        return cls(date, category, amount, comment)

    def __str__(self):
        return f"{self.date} | {self.category} | {self.amount:.2f} | {self.comment}"
