# Завдання 1. Робоче місце програми
from pathlib import Path

print("Tars Zaliznyuk, PZ-11")

script = Path(__file__).resolve()
script_dir = script.parent

print(f"cwd:         {Path.cwd()}")
print(f"script:      {script}")
print(f"script dir:  {script_dir}")
print(f"home:        {Path.home()}")
print()

# Повторний запуск не викликає помилки завдяки exist_ok=True
for folder in ("data", "reports", "backups"):
    (script_dir / folder).mkdir(exist_ok=True)

profile = script_dir / "data" / "profile.txt"
lines = [
    "name: Tars",
    "surname: Zaliznyuk",
    "group: PZ-11",
    "year: 2007",
    "language: Python",
]
profile.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"profile path: {profile}")
print(f"relative:    {profile.relative_to(script_dir)}")
print(f"name:        {profile.name}")
print(f"stem:        {profile.stem}")
print(f"suffix:      {profile.suffix}")
print(f"parent:      {profile.parent.name}")
print(f"size:        {profile.stat().st_size} bytes")
print()

print("project tree:")
for folder in sorted(script_dir.iterdir()):
    if folder.is_dir() and folder.name != "__pycache__":
        print(f"  {folder.name}/")
        for item in sorted(folder.iterdir()):
            if item.is_file():
                print(f"    {item.name}")
