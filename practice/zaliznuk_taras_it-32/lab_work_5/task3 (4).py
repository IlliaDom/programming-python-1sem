# Завдання 3. Бібліотека функцій для вашого прізвища
print("Ivan Petrenko, PZ-11")


def get_initials(name: str, surname: str) -> str:
    """Return initials like I.P."""
    return f"{name[0].upper()}.{surname[0].upper()}."


def count_letters(text: str, letter: str = "a") -> int:
    """Return how many times letter occurs in text."""
    count = 0
    for char in text.lower():
        if char == letter.lower():
            count += 1
    return count


def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u, y) in text."""
    total = 0
    for vowel in "aeiouy":
        total += count_letters(text, vowel)
    return total


def reverse_text(text: str) -> str:
    """Return text in reverse order (loop, no slices)."""
    result = ""
    for char in text:
        result = char + result
    return result


name = "Ivan"
surname = "Petrenko"

print(f"Full name: {name} {surname}")
print(f"Initials: {get_initials(name, surname)}")

vowels = count_vowels(surname)
consonants = len(surname) - vowels
print(f"Letters in surname: {len(surname)}")
print(f"Vowels: {vowels}, consonants: {consonants}")

for vowel in "aeiou":
    print(f"{vowel}: {count_letters(surname, letter=vowel)}")

print(f"Default letter 'a': {count_letters(surname)}")
print(f"Reversed surname: {reverse_text(surname)}")
print(f"Docstring: {count_letters.__doc__}")
print(f"Annotations: {count_letters.__annotations__}")
