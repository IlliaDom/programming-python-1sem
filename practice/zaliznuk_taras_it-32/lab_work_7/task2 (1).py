# Завдання 2. Прізвище як список літер
print("Tars Zaliznyuk, PZ-11")

surname = "Zaliznyuk"
letters = list(surname.lower())
c = len(letters)
print(f"Letters: {letters}")
print(f"Length: {c}")

print(f"First: {letters[0]}")
print(f"Middle: {letters[c // 2]}")
print(f"Last (index -1): {letters[-1]}")
print(f"Last (index c - 1): {letters[c - 1]}")

print(f"First three: {letters[:3]}")
print(f"All except first three: {letters[3:]}")
print(f"Every second: {letters[::2]}")
print(f"Reversed: {letters[::-1]}")
print(f"Last two: {letters[-2:]}")
print(f"Five letters from position {c}: {letters[c:c + 5]}")

# Літери без повторів у порядку першої появи
unique = []
for letter in letters:
    if letter not in unique:
        unique.append(letter)
print(f"Unique: {unique}")

has_repeats = False
for letter in unique:
    times = letters.count(letter)
    if times > 1:
        print(f"{letter}: {times} times")
        has_repeats = True
if not has_repeats:
    print("No repeated letters")

print(f"Alphabetical: {sorted(letters)}")
