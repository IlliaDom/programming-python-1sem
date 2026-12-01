# Завдання 4. Оцінка за 100-бальною шкалою
print("Ivan Petrenko, PZ-11")

TOTAL_LESSONS = 16

score = int(input("Enter your score (integer 0-100): "))
missed = int(input("Enter the number of missed lessons (integer): "))

if score < 0 or score > 100:
    print("Error: score must be in range 0-100")
else:
    if score >= 90:
        grade = "A"
        ects = "excellent"
    elif score >= 82:
        grade = "B"
        ects = "good"
    elif score >= 74:
        grade = "C"
        ects = "good"
    elif score >= 64:
        grade = "D"
        ects = "satisfactory"
    elif score >= 60:
        grade = "E"
        ects = "satisfactory"
    else:
        grade = "F"
        ects = "unsatisfactory"

    # Частка пропущених занять у відсотках
    missed_percent = missed / TOTAL_LESSONS * 100
    barred = missed_percent > 30
    if barred:
        print(f"Warning: not admitted, missed {missed_percent:.1f}% of lessons")

    # Залік складено, якщо бал >= 60 і студента допущено
    if score >= 60 and not barred:
        status = "passed"
    else:
        status = "failed"

    print(f"Score: {score}, grade: {grade} ({ects}), result: {status}")
