# Завдання 3. Ваше ім'я символ за символом
print("Ivan Petrenko, PZ-11")

name = "Ivan"
surname = "Petrenko"

full_name = name + surname
vowels_count = 0
consonants_count = 0

for char in full_name.lower():
    if char in "aeiouy":
        vowels_count += 1
    else:
        consonants_count += 1

print(f"{name} {surname}")
print(f"Vowels: {vowels_count}, consonants: {consonants_count}")
print(f"Total letters: {vowels_count + consonants_count}")

# Перевірка: сума лічильників дорівнює довжині рядка
if vowels_count + consonants_count == len(full_name):
    print("Check passed: counters match the string length")
else:
    print("Check failed")
