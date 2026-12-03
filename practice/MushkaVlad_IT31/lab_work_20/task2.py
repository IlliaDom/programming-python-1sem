from task1 import Person, Student, GroupLeader, student, leader

print("isinstance() checks:")

objects = [("student", student), ("leader", leader)]
classes = [Person, Student, GroupLeader]

for object_name, obj in objects:
    for cls in classes:
        print(f"isinstance({object_name}, {cls.__name__}): {isinstance(obj, cls)}")

print("\nissubclass() checks:")

for child in classes:
    for parent in classes:
        print(f"issubclass({child.__name__}, {parent.__name__}): "
              f"{issubclass(child, parent)}")

print("\nGroupLeader MRO:")
for cls in GroupLeader.__mro__:
    print(cls.__name__)
