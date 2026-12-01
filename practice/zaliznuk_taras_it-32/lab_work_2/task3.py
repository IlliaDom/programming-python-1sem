# Task 3. Zalizniuk, group IT-32

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

print(f"{first_number} + {second_number} = {first_number + second_number}")
print(f"{first_number} - {second_number} = {first_number - second_number}")
print(f"{first_number} * {second_number} = {first_number * second_number}")

if second_number != 0:
    print(f"{first_number} / {second_number} = {first_number / second_number}")
    print(f"{first_number} // {second_number} = {first_number // second_number}")
    print(f"{first_number} % {second_number} = {first_number % second_number}")
else:
    print("Division, floor division and remainder are impossible: second number is 0")

print(f"{first_number} ** {second_number} = {first_number ** second_number}")
