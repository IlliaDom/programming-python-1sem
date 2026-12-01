from datetime import date


class Student:
    college = "FKTBP VNU"   # атрибут класу (спільний для всіх студентів)
    count = 0               # лічильник створених обʼєктів

    def __init__(self, name, surname, group, birth_year):
        self.name = name                # атрибути екземпляра
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year

    def card(self, year=None):
        if year is None:
            year = date.today().year
        lines = [
            self.full_name(),
            f"group: {self.group}",
            f"age in {year}: {self.age(year)}",
        ]
        width = max(len(line) for line in lines)
        border = "+" + "-" * (width + 2) + "+"
        body = [f"| {line.ljust(width)} |" for line in lines]
        return "\n".join([border, *body, border])


if __name__ == "__main__":
    me = Student("Ivan", "Petrenko", "PZ-11", 2007)
    mate = Student("Olena", "Kovalenko", "PZ-11", 2006)

    print(me.card())
    print(mate.card())
