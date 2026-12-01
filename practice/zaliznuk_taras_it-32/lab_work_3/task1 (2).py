# Завдання 1. Знайомство з користувачем
print("Ivan Petrenko, PZ-11")

name = input("Enter your name (text, Enter to skip): ").strip()
age = int(input("Enter your age (integer): "))

# Порожній рядок вважається False
if not name:
    print("Name was not entered")
    name = "Anonymous"

if age < 0:
    category = "invalid value"
elif age <= 6:
    category = "child"
elif age <= 17:
    category = "schoolchild"
elif age <= 64:
    category = "adult"
else:
    category = "senior"

print(f"Hello, {name}! Your category: {category}")
