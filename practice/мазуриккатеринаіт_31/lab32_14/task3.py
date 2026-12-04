# Завдання 3. QR-код із моїми контактами
import sys
from pathlib import Path

NAME = "Bohdana Tsykhovych"
GROUP = "IT-32"
CONTACT = Path(__file__).resolve().parent / "contact.png"


def main():
    print(f"{NAME}, {GROUP}", flush=True)
    import qrcode

    try:
        email = input("Введи свій email: ").strip()
    except EOFError:
        sys.exit("Потрібно ввести свій email.")

    local, separator, domain = email.partition("@")
    if not separator or not local or "." not in domain or "@" in domain or any(
        character.isspace() for character in email
    ):
        sys.exit("Перевір написання email.")

    text = f"{NAME}, {GROUP}, {email}"
    image = qrcode.make(text)
    image.save(CONTACT)
    print(f"saved: {CONTACT.name}")


if __name__ == "__main__":
    main()
