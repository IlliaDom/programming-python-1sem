# Завдання 4. Розбиття програми на функції


def read_grade(prompt):
    """Ask for a grade until an integer from 0 to 100 is entered."""
    while True:
        text = input(prompt).strip()
        if not text.isdigit():
            print("Error: digits only")
            continue
        grade = int(text)
        if grade > 100:
            print("Error: the value must be between 0 and 100")
            continue
        return grade


def to_letter(grade):
    """Return the letter grade (A-F) for a 100-point grade."""
    if grade >= 90:
        return "A"
    if grade >= 82:
        return "B"
    if grade >= 74:
        return "C"
    if grade >= 64:
        return "D"
    if grade >= 60:
        return "E"
    return "F"


def average(grades):
    """Return the arithmetic mean of a list of grades."""
    return sum(grades) / len(grades)


def count_above(grades, limit):
    """Return how many grades are greater than limit."""
    count = 0
    for grade in grades:
        if grade > limit:
            count += 1
    return count


def print_report(name, group, grades):
    """Print the report for the student's grades."""
    mean = average(grades)
    grades_text = " ".join(str(grade) for grade in grades)
    print("--- Report ---")
    print(f"Student: {name}, group {group}")
    print(f"Grades: {grades_text}")
    print(f"Average: {mean:.2f} -> {to_letter(round(mean))}")
    print(f"Best: {max(grades)}, worst: {min(grades)}")
    print(f"Above average: {count_above(grades, mean)}")


def main():
    """Read the grades and print the report."""
    name = "Ivan Petrenko"
    group = "PZ-11"
    first_name = "Ivan"
    n = max(3, len(first_name))  # кількість літер в імені, мінімум 3

    print(f"{name}, {group}")
    grades = []
    for number in range(1, n + 1):
        grades.append(read_grade(f"Grade {number} (0-100): "))
    print_report(name, group, grades)


main()
