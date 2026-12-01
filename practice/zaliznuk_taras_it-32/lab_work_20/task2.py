from task1 import Person, Student, GroupLeader

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

classes = [Person, Student, GroupLeader]
objects = {
    "person": Person("Petro", "Ivanenko"),
    "me": Student("Ivan", "Petrenko", "PZ-11"),
    "leader": GroupLeader("Olena", "Koval", "PZ-11", "+380 67 000 00 00"),
}

print("\nisinstance(object, class):")
print(f"{'':10}" + "".join(f"{c.__name__:>12}" for c in classes))
for label, obj in objects.items():
    print(f"{label:10}" + "".join(f"{str(isinstance(obj, c)):>12}" for c in classes))

print("\nissubclass(class_row, class_column):")
print(f"{'':12}" + "".join(f"{c.__name__:>12}" for c in classes))
for row in classes:
    print(f"{row.__name__:12}" + "".join(f"{str(issubclass(row, col)):>12}" for col in classes))

print("\nGroupLeader.__mro__:")
for cls in GroupLeader.__mro__:
    print(" ", cls)
print("\nmethod describe() is searched in this order: GroupLeader -> Student -> Person -> object")
