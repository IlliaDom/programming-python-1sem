# Завдання 1. Клас Student
from datetime import date

NAME = "Bohdana"
SURNAME = "Tsykhovych"
GROUP = "IT-32"
BIRTH_YEAR = 2008
CLASSMATE_NAME = "Karina"
CLASSMATE_SURNAME = "Pikul"
CLASSMATE_BIRTH_YEAR = 2008


class Student:
    college = "FKTBP VNU"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year

    def card(self):
        year = date.today().year
        lines = [self.full_name(), f"group: {self.group}",
                 f"age in {year}: {self.age(year)}"]
        width = max(len(line) for line in lines)
        border = "+" + "-" * (width + 2) + "+"
        rows = [f"| {line:<{width}} |" for line in lines]
        return "\n".join([border, *rows, border])


def read_birth_year(prompt):
    year = int(input(prompt))
    if not 1 <= year <= date.today().year:
        raise ValueError("перевір рік народження")
    return year


def read_students():
    birth_year = BIRTH_YEAR if BIRTH_YEAR is not None else read_birth_year(
        "Твій рік народження: "
    )
    name = CLASSMATE_NAME or input("Ім’я одногрупника латиницею: ").strip()
    surname = CLASSMATE_SURNAME or input("Прізвище одногрупника латиницею: ").strip()
    if not name or not surname:
        raise ValueError("вкажи ім’я та прізвище одногрупника")

    classmate_year = CLASSMATE_BIRTH_YEAR if CLASSMATE_BIRTH_YEAR is not None else (
        read_birth_year("Рік народження одногрупника: ")
    )
    return (Student(NAME, SURNAME, GROUP, birth_year),
            Student(name, surname, GROUP, classmate_year))


def main():
    student, classmate = read_students()
    print(student.card())
    print(classmate.card())


if __name__ == "__main__":
    try:
        main()
    except (ValueError, EOFError) as error:
        raise SystemExit(f"Помилка введення: {error}")
