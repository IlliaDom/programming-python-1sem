# Завдання 1. Person → Student → GroupLeader
class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def describe(self):
        return f"{self.name} {self.surname}"


class Student(Person):
    def __init__(self, name, surname, group):
        super().__init__(name, surname)
        self.group = group

    def describe(self):
        return f"{super().describe()}, {self.group}"


class GroupLeader(Student):
    def __init__(self, name, surname, group, phone):
        super().__init__(name, surname, group)
        self.phone = phone

    def describe(self):
        return f"{super().describe()}, group leader, {self.phone}"


def read_leader():
    name = input("Ім’я старости латиницею: ").strip()
    surname = input("Прізвище старости латиницею: ").strip()
    phone = input("Телефон старости: ").strip()
    if not name or not surname or not phone:
        raise ValueError("Заповни ім’я, прізвище та телефон старости.")
    return GroupLeader(name, surname, "IT-32", phone)


def main():
    student = Student("Bohdana", "Tsykhovych", "IT-32")
    print(student.describe())
    leader = read_leader()
    print(leader.describe())


if __name__ == "__main__":
    try:
        main()
    except (EOFError, ValueError) as error:
        raise SystemExit(f"Помилка: {error}")
