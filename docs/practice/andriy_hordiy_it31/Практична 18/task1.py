from datetime import date
class Student:
    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
    def full_name(self):
        return f"{self.name} {self.surname}"
    def age(self):
        return date.today().year - self.birth_year
    def card(self):
        return f"+---------------------+\n| {self.full_name():^20}|\n| {self.group:^19} | \n| {self.age():^19} |\n+---------------------+"
me = Student("Андрій", "Гордій","IT-31", 2009)
print(me.full_name())
print(me.age())
print(me.card())


friend = Student("Максим", "Максимович","Тест", 2000)
print(friend.full_name())
print(friend.age())
print(friend.card())