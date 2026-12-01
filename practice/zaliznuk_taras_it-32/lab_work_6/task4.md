# Завдання 4. Гілка та Pull Request

```bash
git switch -c add-about
```
Додайте файл `about.py` (є в архіві) і перевірте: `python3 about.py`
```bash
git add about.py
git commit -m "Add personal information script"
git push -u origin add-about
```
На GitHub: Compare & pull request.
- Заголовок: `Add personal information script`
- Опис (приклад):
  ```
  Adds about.py, which prints a personal information card.
  Run: python3 about.py
  Expected output:
  Name: Ivan Petrenko
  Group: PZ-11
  Age in 2026: 19
  Favourite language: Python
  ```
Відкрийте вкладку Files changed - знімок.

## Доопрацювання
Не зливаючи PR, додайте в `main()` у `about.py` рядок
(після `print("Favourite language: Python")`):
```python
    print(f"Letters in surname: {len(surname)}")
```
```bash
git add about.py
git commit -m "Add surname length to output"
git push
```
Оновіть сторінку PR - знімок із двома комітами.

## Злиття та прибирання
На GitHub: Merge pull request -> Confirm -> Delete branch. Потім локально:
```bash
git switch main
git pull
git branch -d add-about
git fetch --prune
git log --oneline               # знімок: в main є новий код
```
