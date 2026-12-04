# Завдання 2. Атрибути класу й екземпляра
from task1 import Student, read_students


def main():
    student, classmate = read_students()

    print(f"Student.college: {Student.college}")
    print(f"student.college: {student.college}")
    print(f"classmate.college: {classmate.college}")

    student.college = "Personal college label"
    print("\nПісля присвоєння student.college")
    print(f"Student.college: {Student.college}")
    print(f"student.college: {student.college}")
    print(f"classmate.college: {classmate.college}")

    print("\nstudent.__dict__:", student.__dict__)
    print("classmate.__dict__:", classmate.__dict__)
    print("Student.__dict__ (college, count):",
          {key: Student.__dict__[key] for key in ("college", "count")})
    print("Створено студентів:", Student.count)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, EOFError) as error:
        raise SystemExit(f"Помилка введення: {error}")
