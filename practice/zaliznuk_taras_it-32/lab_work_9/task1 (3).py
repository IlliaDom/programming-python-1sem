# Завдання 1. Ім'я та група
print("Tars Zaliznyuk, PZ-11")

# Навмисно недбалий запис: зайві пробіли та змішаний регістр
raw_name = "   zALIZNYUK   tARS   oLEHOVYCH  "
full_name = " ".join(raw_name.split()).title()
print(f"Full name: {full_name}")
print(f"Length: {len(full_name)}")

surname, name, patronymic = full_name.split()

print(f"First and last letter of surname: {surname[0]} {surname[-1]}")
print(f"Surname reversed: {surname[::-1]}")
print(f"Short form: {surname} {name[0]}. {patronymic[0]}.")
print(f"Initials: {surname[0]}{name[0]}{patronymic[0]}")

vowels = 0
for char in full_name.lower():
    if char in "aeiouy":
        vowels += 1
print(f"Vowels in full name: {vowels}")

group = "PZ-11"
dash = group.find("-")
before = group[:dash]
after = group[dash + 1:]
print(f"Group part before dash: {before}")
print(f"Group part after dash: {after}")
print(f"Part after dash is a number: {after.isdigit()}")

login = f"{name[0].lower()}.{surname.lower()}"
email = f"{login}@student.edu.ua"
print(f"Login: {login}")
print(f"Email: {email}")
