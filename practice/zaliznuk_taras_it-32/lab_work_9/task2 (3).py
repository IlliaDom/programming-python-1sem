# Завдання 2. Рядок з оцінками
print("Tars Zaliznyuk, PZ-11")

grades_text = "92, 85, 100, 78, 88, 95"
grades = []
for part in grades_text.split(", "):
    grades.append(int(part))

average = sum(grades) / len(grades)
print(f"Average: {average:.2f}")
print(f"Highest: {max(grades)}, lowest: {min(grades)}")

grades_joined = " | ".join(str(grade) for grade in grades)
print(f"Grades: {grades_joined}")

subjects_text = "Programming, Discrete Math, English, Physics, Databases, Algorithms"
subjects = subjects_text.split(", ")
print(f"Subjects: {subjects}")

# Таблиця з вирівнюванням колонок
print(f"{'#':<4}{'Subject':<16}{'Grade':>5}")
for number in range(len(subjects)):
    print(f"{number + 1:<4}{subjects[number]:<16}{grades[number]:>5}")

longest = max(subjects, key=len)
print(f"Longest subject: {longest} ({len(longest)} characters)")
