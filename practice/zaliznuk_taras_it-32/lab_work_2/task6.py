# Task 6. Zalizniuk, group IT-32

user_name = input("Enter your name: ")
age_text = input("Enter your age: ")

try:
    age = int(age_text)
except ValueError:
    print("Error: age must be a whole number (for example 19), not 19.5")
    raise SystemExit

in_range = 18 <= age <= 60
is_even = age % 2 == 0
both_conditions = in_range and is_even
any_condition = in_range or is_even

print(f"Hello, {user_name}!")
print(f"Age is between 18 and 60 inclusive: {in_range}")
print(f"Age is an even number: {is_even}")
print(f"Both conditions are true (and): {both_conditions}")
print(f"At least one condition is true (or): {any_condition}")

if age < 60:
    print(f"Years left until 60: {60 - age}")
else:
    print("You are already 60 or older, no years left until 60")
