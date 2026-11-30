from task1 import Person, Student, GroupLeader

student = Student("Nikita", "Krilovets", "IT-31")
leader = GroupLeader("Olena", "Koval", "IT-31", "+380 67 000 00 00")

classes = [Person, Student, GroupLeader]

print("Перевірка isinstance():")
for obj in [student, leader]:
    for cls in classes:
        print(f"{obj.__class__.__name__} is {cls.__name__}: {isinstance(obj, cls)}")

print("\nПеревірка issubclass():")
for child in classes:
    for parent in classes:
        print(f"{child.__name__} is subclass of {parent.__name__}: {issubclass(child, parent)}")

print("\nПорядок пошуку методів GroupLeader:")
print(GroupLeader.__mro__)
