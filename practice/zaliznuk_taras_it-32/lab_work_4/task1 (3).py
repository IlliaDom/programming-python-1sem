# Завдання 1. Числовий ряд від дня народження
print("Ivan Petrenko, PZ-11")

d = 14  # день народження
c = 8   # кількість літер у прізвищі

# for version
print(f"Numbers from {d} to 31:", end="")
count = 0
total = 0
product = 1
even_count = 0
odd_count = 0
for number in range(d, 32):
    print(f" {number}", end="")
    count += 1
    total += number
    product *= number
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print()
print(f"Count: {count}")
print(f"Sum: {total}")
print(f"Product: {product}")
print(f"Average: {total / count:.2f}")
print(f"Even: {even_count}, odd: {odd_count}")

# while version
print("--- while version ---")
print(f"Numbers from {d} to 31:", end="")
count = 0
total = 0
product = 1
even_count = 0
odd_count = 0
number = d
while number <= 31:
    print(f" {number}", end="")
    count += 1
    total += number
    product *= number
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
    number += 1
print()
print(f"Count: {count}")
print(f"Sum: {total}")
print(f"Product: {product}")
print(f"Average: {total / count:.2f}")
print(f"Even: {even_count}, odd: {odd_count}")

# Зворотний відлік від c до 1
print("Countdown:", end="")
for number in range(c, 0, -1):
    print(f" {number}", end="")
print()
