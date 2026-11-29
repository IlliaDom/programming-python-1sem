from task3 import expenses, YearlyExpense

expenses.append(
    YearlyExpense("2026-01-01", "yearly_subscription", 1200)
)

total = 0

for expense in expenses:
    cost = expense.monthly_cost()
    total += cost
    print(f"{expense.category}: {cost:.2f} UAH")

print(f"\nTotal monthly cost: {total:.2f} UAH")
