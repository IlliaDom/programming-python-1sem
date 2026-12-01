# Завдання 1. Візитка: від функції без параметрів до функції з параметрами
print("Ivan Petrenko, PZ-11")


def print_card():
    """Print the card using hard-coded personal data."""
    print("Name: Ivan Petrenko")
    print("Group: PZ-11")
    print("Birth year: 2007")


# Параметр зі значенням за замовчуванням має стояти після звичайних,
# тому year іде перед group
def print_card_args(name, surname, year, group="PZ-11"):
    """Print the card using values passed as arguments."""
    print(f"{name} {surname}, {group}, {year}")


for number in range(1, 4):
    print(f"--- no parameters, call {number} ---")
    print_card()

print("--- positional arguments ---")
print_card_args("Ivan", "Petrenko", 2007, "PZ-11")

print("--- keyword arguments ---")
print_card_args(year=2007, group="PZ-11", surname="Petrenko", name="Ivan")

print("--- mixed arguments ---")
print_card_args("Ivan", "Petrenko", year=2007, group="PZ-11")

print("--- default group ---")
print_card_args("Ivan", "Petrenko", 2007)

# Виклик з відсутніми аргументами: ловимо помилку, щоб показати її текст
print("--- missing arguments ---")
try:
    print_card_args("Ivan")
except TypeError as error:
    print(f"TypeError: {error}")

# Цей виклик закоментований: він викликає SyntaxError ще до запуску програми
# print_card_args(name="Ivan", "Petrenko")
