# Завдання 4. Повторюваний запит із перевіркою
print("Ivan Petrenko, PZ-11")

attempts = 0
while True:
    text = input("Enter your score (0-100): ").strip()
    attempts += 1

    # Перевірка, що введено ціле число (можливо від'ємне)
    if not text.lstrip("-").isdigit():
        print("Please enter an integer")
        continue

    score = int(text)
    if score < 0:
        print("Score cannot be negative")
    elif score > 100:
        print("Score is too big, maximum is 100")
    else:
        break

print(f"Accepted after {attempts} attempts")

if score >= 90:
    grade = "A"
elif score >= 82:
    grade = "B"
elif score >= 74:
    grade = "C"
elif score >= 64:
    grade = "D"
elif score >= 60:
    grade = "E"
else:
    grade = "F"

print(f"Grade: {grade}")
