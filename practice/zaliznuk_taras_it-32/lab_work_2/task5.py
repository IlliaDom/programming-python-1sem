# Task 5. Zalizniuk, group IT-32

birth_day = 15
birth_month = 4

# Part 1, number 1: birth day
number = birth_day
is_positive = number > 0
is_even = number % 2 == 0
is_positive_and_even = is_positive and is_even
print(f"Number {number}: positive = {is_positive}, even = {is_even}, both = {is_positive_and_even}")

# Part 1, number 2: product of day and month
number = birth_day * birth_month
is_positive = number > 0
is_even = number % 2 == 0
is_positive_and_even = is_positive and is_even
print(f"Number {number}: positive = {is_positive}, even = {is_even}, both = {is_positive_and_even}")

# Різниця: обидва числа додатні, але 15 непарне, а 60 парне,
# тому and дає False для першого числа і True для другого.
