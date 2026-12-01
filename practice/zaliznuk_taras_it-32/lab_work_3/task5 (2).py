# Завдання 5. Перевірка коректності дати
print("Ivan Petrenko, PZ-11")

day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

if month < 1 or month > 12:
    print("Date is invalid: month must be in range 1-12")
elif year <= 0:
    print("Date is invalid: year must be positive")
else:
    # Визначення кількості днів у місяці
    if month in (1, 3, 5, 7, 8, 10, 12):
        days_in_month = 31
    elif month in (4, 6, 9, 11):
        days_in_month = 30
    else:
        # Лютий: перевірка на високосний рік
        if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
            days_in_month = 29
        else:
            days_in_month = 28

    if day < 1:
        print("Date is invalid: day must be at least 1")
    elif day > days_in_month:
        print(f"Date is invalid: month {month} has only {days_in_month} days")
    else:
        print("Date is valid")
