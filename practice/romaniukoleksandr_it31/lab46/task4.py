print("Oleksandr Romaniuk, IT-31")

class Expense():
    def __init__(self, expenses):
        self.expenses = expenses
    
    def balance_change(self):
        return -self.expenses

class Income():
    def __init__(self, income):
        self.income = income
    
    def balance_change(self):
        return self.income

class Transfer():
    def __init__(self, transferes):
        self.transferes = transferes
    
    def balance_change(self):
        return 0


balance_list = [Income(800), Expense(24), Expense(1024), Income(5000), Expense(155), Transfer(3000)]

money_left = 0
income = 0
expenses = 0
transfers = 0

for item in balance_list:
    money_left += item.balance_change()

    if isinstance(item, Income):
        income += item.balance_change()
        continue

    if isinstance(item, Expense):
        expenses += item.balance_change()
        continue

    if isinstance(item, Transfer):
        expenses += item.balance_change()
        continue

print(f"{"income:":<11} {income:.2f}")
print(f"{"expenses:":<10} {expenses:.2f}")
print(f"{"transfers:":<11} {transfers:.2f}")
print(f"{"balance:":<11} {money_left:.2f}")