"""Module for working with files: list, search and create.

Author: Tars Zaliznyuk, group PZ-11.
"""
from pathlib import Path


def list_files(directory):
    """Return the names of all files in a directory.

    Parameters:
        directory: path to the directory (str or Path).

    Returns:
        A sorted list of file names (str). Subdirectories are not included.
    """
    names = []
    for item in Path(directory).iterdir():
        if item.is_file():
            names.append(item.name)
    return sorted(names)


def find_files(directory, substring):
    """Find files whose names contain a given substring.

    Parameters:
        directory: path to the directory (str or Path).
        substring: text to look for in file names (case-sensitive).

    Returns:
        A sorted list of matching file names (str); empty if nothing is found.
    """
    found = []
    for name in list_files(directory):
        if substring in name:
            found.append(name)
    return found


def create_file(path, text):
    """Create a text file with the given content (UTF-8).

    If the file already exists, it is overwritten.

    Parameters:
        path: path of the new file (str or Path).
        text: text to write into the file.

    Returns:
        The Path of the created file.
    """
    file_path = Path(path)
    file_path.write_text(text, encoding="utf-8")
    return file_path


if __name__ == "__main__":
    # Самоперевірка: виконується лише при запуску модуля напряму
    import tempfile

    print("Tars Zaliznyuk, PZ-11")
    with tempfile.TemporaryDirectory() as folder:
        create_file(Path(folder) / "report_zaliznyuk.txt", "report")
        create_file(Path(folder) / "notes.md", "notes")
        (Path(folder) / "subfolder").mkdir()

        files = list_files(folder)
        print(f"list_files: {files}")
        assert files == ["notes.md", "report_zaliznyuk.txt"]

        found = find_files(folder, "report")
        print(f"find_files('report'): {found}")
        assert found == ["report_zaliznyuk.txt"]

        assert find_files(folder, "missing") == []
        print("find_files('missing'): []")

        created = create_file(Path(folder) / "new.txt", "Tars")
        print(f"create_file: {created.name}, content: {created.read_text(encoding='utf-8')}")
        assert created.read_text(encoding="utf-8") == "Tars"
    print("Self-check passed")
