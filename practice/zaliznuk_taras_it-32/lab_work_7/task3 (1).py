# Завдання 3. Предмети семестру


def get_subjects():
    """Return the list of subjects as (title, pairs, grade) tuples."""
    return [
        ("Programming", 4, 11),
        ("Discrete Math", 2, 9),
        ("English", 2, 10),
        ("Physics", 1, 7),
    ]


def print_table(subjects):
    """Print the subjects table numbered from 1."""
    print(f"{'#':<3}{'Subject':<15}{'Pairs':>5}{'Grade':>7}")
    for number, (title, pairs, grade) in enumerate(subjects, start=1):
        print(f"{number:<3}{title:<15}{pairs:>5}{grade:>7}")


def total_pairs(subjects):
    """Return the total number of pairs per week."""
    total = 0
    for subject in subjects:
        total += subject[1]
    return total


def find_most_pairs(subjects):
    """Return the subject with the most pairs per week."""
    best = subjects[0]
    for subject in subjects:
        if subject[1] > best[1]:
            best = subject
    return best


def find_weakest(subjects):
    """Return the subject with the lowest grade."""
    weakest = subjects[0]
    for subject in subjects:
        if subject[2] < weakest[2]:
            weakest = subject
    return weakest


def get_titles(subjects):
    """Return the list of subject titles."""
    titles = []
    for subject in subjects:
        titles.append(subject[0])
    return titles


def get_grades(subjects):
    """Return the list of grades."""
    grades = []
    for subject in subjects:
        grades.append(subject[2])
    return grades


def get_good_titles(subjects, limit):
    """Return titles of subjects with a grade of limit or higher."""
    titles = []
    for title, pairs, grade in subjects:
        if grade >= limit:
            titles.append(title)
    return titles


def print_histogram(subjects):
    """Print a histogram where each grade is shown as # symbols."""
    for title, pairs, grade in subjects:
        print(f"{title}: {'#' * grade}")


def retake_weakest(subjects):
    """Return a new list where the weakest subject got +2 points (max 12)."""
    weakest = find_weakest(subjects)
    updated = []
    for subject in subjects:
        if subject == weakest:
            new_grade = min(subject[2] + 2, 12)
            print(f"Retake: {subject[0]} {subject[2]} -> {new_grade}")
            updated.append((subject[0], subject[1], new_grade))
        else:
            updated.append(subject)
    return updated


def main():
    """Run all steps of the task."""
    print("Tars Zaliznyuk, PZ-11")
    subjects = get_subjects()

    print_table(subjects)
    print(f"Pairs per week: {total_pairs(subjects)}")

    most = find_most_pairs(subjects)
    print(f"Most pairs: {most[0]} ({most[1]})")
    weakest = find_weakest(subjects)
    print(f"Weakest subject: {weakest[0]} ({weakest[2]})")

    grades = get_grades(subjects)
    average = sum(grades) / len(grades)
    print(f"Titles: {get_titles(subjects)}")
    print(f"Grades: {grades}, average: {average:.2f}")
    print(f"Grade 10+: {get_good_titles(subjects, 10)}")

    print_histogram(subjects)

    subjects = retake_weakest(subjects)
    print(f"Subjects: {subjects}")


main()
