import practice12.tsos_files as files

directory = "."

print("Список файлів:")
print(files.list_files(directory))

print("Пошук файлів .py:")
print(files.find_files(directory, ".py"))

print("Створення файлу:")
files.create_file(
    "Nazar_Tsos_IT-31.txt",
    "Назар Цьось, група ІТ-31"
)
print("Файл створено!")