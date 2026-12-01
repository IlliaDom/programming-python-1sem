from task1 import Student

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

a = Student("Ivan", "Petrenko", "PZ-11", 2007)
b = Student("Olena", "Kovalenko", "PZ-11", 2006)

print("college via class:", Student.college)
print("college via a:", a.college)
print("college via b:", b.college)

# Присвоєння через обʼєкт створює НОВИЙ атрибут екземпляра в a.__dict__,
# а атрибут класу Student.college залишається без змін.
a.college = "Another college"
print("--- after a.college = 'Another college'")
print("a.college:", a.college)
print("b.college:", b.college)
print("Student.college:", Student.college)

print("--- where attributes are stored")
print("a.__dict__:", a.__dict__)
print("b.__dict__:", b.__dict__)
class_attrs = {k: v for k, v in Student.__dict__.items() if k in ("college", "count")}
print("Student.__dict__ (college, count):", class_attrs)

print("students created:", Student.count)
