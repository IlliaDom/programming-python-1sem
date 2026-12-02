class Student:
    college = "ФКТБП ВНУ"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"


student1 = Student("Карина", "Пікуль", "ІТ-32", 2009)
student2 = Student("Настя", "Кузніцова", "ІТ-32", 2008)

print("Коледж через клас:", Student.college)
print("Коледж через об'єкт:", student1.college)

student1.college = "Інший коледж"

print("Коледж Карини:", student1.college)
print("Коледж Насті:", student2.college)

print("Кількість студентів:", Student.count)

print("Атрибути об'єкта:", student1.__dict__)
print("Атрибути класу:", Student.__dict__)