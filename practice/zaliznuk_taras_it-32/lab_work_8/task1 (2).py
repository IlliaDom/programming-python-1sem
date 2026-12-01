# Завдання 1. Словник "про мене"
print("Tars Zaliznyuk, PZ-11")

me = {
    "name": "Tars",
    "surname": "Zaliznyuk",
    "group": "PZ-11",
    "city": "Lviv",
    "birth_year": 2007,
    "hobbies": ["chess", "running", "guitar"],
}

# Кожна пара окремим рядком
for key, value in me.items():
    print(f"{key}: {value}")

print(f"Keys: {list(me.keys())}")
print(f"Number of pairs: {len(me)}")

print(f"Group: {me['group']}")
# me["email"] завершило б програму помилкою KeyError, бо такого ключа ще немає,
# а get() у цьому випадку просто повертає запасне значення.
print(f"Email: {me.get('email', 'unknown')}")

# Зміни словника
me["email"] = "tars.zaliznyuk@student.example.com"
me["city"] = "Kyiv"
removed_year = me.pop("birth_year")
print(f"Removed birth_year: {removed_year}")
print(f"Dictionary after changes: {me}")

print(f"Has key phone: {'phone' in me}")
