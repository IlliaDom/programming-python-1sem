# Task 1. Zalizniuk, group IT-32

# Four variables of different types
birth_year = 2007
height_m = 1.80
full_name = "Taras Zalizniuk"
has_scholarship = False

print("--- Before changing types ---")
print(f"birth_year = {birth_year}, type: {type(birth_year)}")
print(f"height_m = {height_m}, type: {type(height_m)}")
print(f"full_name = {full_name}, type: {type(full_name)}")
print(f"has_scholarship = {has_scholarship}, type: {type(has_scholarship)}")

# Change the type of two variables
birth_year = "two thousand seven"
has_scholarship = 0.5

print("--- After changing types ---")
print(f"birth_year = {birth_year}, type: {type(birth_year)}")
print(f"has_scholarship = {has_scholarship}, type: {type(has_scholarship)}")

# Try to add one to a variable that is now a string
try:
    result = birth_year + 1
    print(f"birth_year + 1 = {result}")
except TypeError as error:
    print(f"Error: {error}")

# The + operator for strings joins them together (concatenation)
joined = birth_year + " 1"
print(f"birth_year + ' 1' = {joined}")
