# Завдання 1. Список власних оцінок
print("Tars Zaliznyuk, PZ-11")

c = 9  # кількість літер у прізвищі Zaliznyuk = кількість оцінок
grades = [9, 11, 8, 12, 10, 7, 12, 9, 11]  # мої оцінки (1-12)

total = sum(grades)
average = total / len(grades)
print(f"Grades: {grades}")
print(f"Count: {len(grades)}")
print(f"Sum: {total}")
print(f"Best: {max(grades)}, worst: {min(grades)}")
print(f"Average: {average:.2f}")

# sorted() створює новий список, оригінал не змінюється
ranked = sorted(grades, reverse=True)
print(f"Sorted best to worst: {ranked}")
print(f"Original: {grades}")

print(f"Top 3: {ranked[:3]}")
print(f"Bottom 3: {ranked[-3:]}")

worst_position = grades.index(min(grades)) + 1
print(f"Worst grade was number {worst_position}")

above_average = []
for grade in grades:
    if grade > average:
        above_average.append(grade)
print(f"Above average: {above_average}, count: {len(above_average)}")

print(f"Has 12: {12 in grades}")
print(f"Has 1: {1 in grades}")

# Зміни списку
grades.append(c % 12 + 1)
print(f"After append: {grades}")

grades.insert(0, 12)
print(f"After insert: {grades}")

grades.remove(min(grades))
print(f"After removing the worst: {grades}")

removed = grades.pop()
print(f"Popped last grade: {removed}")
print(f"After pop: {grades}")

print(f"Number of 12s: {grades.count(12)}")

# sort() змінює сам список і повертає None
result = grades.sort()
print(f"Value returned by sort(): {result}")
print(f"Sorted list: {grades}")
