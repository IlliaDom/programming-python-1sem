from datetime import date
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
    def age(self):
        return date.today().year - self.birth_year
    def card(self):
        return f"+---------------------+\n| {self.full_name():^20}|\n| {self.group:^19} | \n| {self.age():^19} |\n+---------------------+"
print(Student.college)
me = Student("Андрій", "Гордій","IT-31", 2009)
print(me.college)
friend = Student("Максим", "Максимович","Тест", 2000)
friend.college = "TFK LNTU"
print(friend.college)
print( "Всього студентів:",Student.count)