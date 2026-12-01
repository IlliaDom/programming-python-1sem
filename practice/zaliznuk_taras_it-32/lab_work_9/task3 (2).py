# Завдання 3. Речення про себе
print("Tars Zaliznyuk, PZ-11")

about = "I study Python at college and I like chess."
day = 14  # день народження = зсув шифру


def is_palindrome(text):
    """Return True if text reads the same backwards (ignoring case and spaces)."""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def caesar(text, shift):
    """Encrypt text with the Caesar cipher (a negative shift decrypts)."""
    result = ""
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


words = about.rstrip(".").split()
print(f"Words: {len(words)}")
print(f"Longest word: {max(words, key=len)}")
print(f"Words in reverse order: {' '.join(words[::-1])}")
print(f"Letter a: {about.lower().count('a')} times")
print(f"Title case: {about.title()}")
print(f"With underscores: {about.replace(' ', '_')}")

for text in ("Tars Zaliznyuk", "Never odd or even"):
    print(f"Palindrome '{text}': {is_palindrome(text)}")

encrypted = caesar("Tars Zaliznyuk", day)
decrypted = caesar(encrypted, -day)
print(f"Encrypted (shift {day}): {encrypted}")
print(f"Decrypted: {decrypted}")
