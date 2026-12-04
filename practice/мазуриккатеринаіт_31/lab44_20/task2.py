# Завдання 2. isinstance, issubclass та MRO
from task1 import Person, Student, GroupLeader


def main():
    print("Bohdana Tsykhovych, IT-32")
    objects = [Person("Bohdana", "Tsykhovych"),
               Student("Bohdana", "Tsykhovych", "IT-32"),
               GroupLeader("Bohdana", "Tsykhovych", "IT-32", "")]
    classes = (Person, Student, GroupLeader)
    print("\nisinstance(object, class)")
    print(f"{'Object':<14}" + "".join(f"{cls.__name__:>14}" for cls in classes))
    for obj in objects:
        print(f"{type(obj).__name__:<14}" +
              "".join(f"{str(isinstance(obj, cls)):>14}" for cls in classes))

    print("\nissubclass(child, parent)")
    print(f"{'Child':<14}" + "".join(f"{cls.__name__:>14}" for cls in classes))
    for child in classes:
        print(f"{child.__name__:<14}" +
              "".join(f"{str(issubclass(child, parent)):>14}" for parent in classes))

    print("\nGroupLeader.__mro__:", GroupLeader.__mro__)


if __name__ == "__main__":
    main()
