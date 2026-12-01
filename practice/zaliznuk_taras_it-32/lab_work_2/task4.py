# Task 4. Zalizniuk, group IT-32

surname = "Zalizniuk"
birth_day = 15
birth_month = 4

a = birth_day
b = birth_month
c = len(surname)

print(f"a = {a}, b = {b}, c = {c}")

# Three expressions that give True
day_greater_than_month = a > b
month_between_surname_and_day = b <= c <= a  # chain of comparisons
day_not_equal_to_letters = a != c

# Three expressions that give False
month_at_least_letters = b >= c
day_equal_to_letters = a == c
letters_less_than_month = c < b

print(f"a > b: {day_greater_than_month}, type: {type(day_greater_than_month)}")
print(f"b <= c <= a: {month_between_surname_and_day}, type: {type(month_between_surname_and_day)}")
print(f"a != c: {day_not_equal_to_letters}, type: {type(day_not_equal_to_letters)}")
print(f"b >= c: {month_at_least_letters}, type: {type(month_at_least_letters)}")
print(f"a == c: {day_equal_to_letters}, type: {type(day_equal_to_letters)}")
print(f"c < b: {letters_less_than_month}, type: {type(letters_less_than_month)}")
