# Програма, яка використовує модуль zaliznyuk_files
from pathlib import Path

import zaliznyuk_files

print("Tars Zaliznyuk, PZ-11")

# Каталог для перегляду: тут - каталог програми.
# Можна замінити, наприклад, на Path.home() / "Downloads"
directory = Path(__file__).resolve().parent
substring = "files"

print(f"Directory: {directory}")

files = zaliznyuk_files.list_files(directory)
print(f"Files ({len(files)}):")
for name in files:
    print(f"  {name}")

found = zaliznyuk_files.find_files(directory, substring)
print(f"Files containing '{substring}': {found}")

info_path = directory / "zaliznyuk_info.txt"
text = "Name: Tars\nSurname: Zaliznyuk\nGroup: PZ-11\n"
created = zaliznyuk_files.create_file(info_path, text)
print(f"Created: {created.name}")
print(created.read_text(encoding="utf-8"), end="")
