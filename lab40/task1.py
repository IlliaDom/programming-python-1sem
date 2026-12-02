class Student:
    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year

    def card(self, year):
        return (
            f"Студент: {self.full_name()}\n"
            f"Група: {self.group}\n"
            f"Вік у {year} році: {self.age(year)}"
        )


student1 = Student("Карина", "Пікуль", "ІТ-32", 2009)
student2 = Student("Настя", "Кузніцова", "ІТ-32", 2008)

print(student1.card(2026))
print()
print(student2.card(2026))