# Завдання 2. Історія, .gitignore та скасування змін

## 2.1 __pycache__ і .gitignore
```bash
python3 practice5/task1.py      # з'явиться practice5/__pycache__
git status                      # __pycache__ видно (Untracked)
```
Створіть `.gitignore` (є в архіві), далі:
```bash
git status                      # знімок: __pycache__ зник, лишився .gitignore
git add .gitignore
git commit -m "Add gitignore for Python project"
```

## 2.2 Скасування незакомічених змін
Відкрийте `README.md`, зіпсуйте назву групи (наприклад, PZ-11 -> XX-99), збережіть.
```bash
git diff                        # знімок
git restore README.md
git status                      # чисто: nothing to commit, working tree clean
```

## 2.3 Виправлення останнього коміту
Додайте в `README.md` рядок `Email: your.email@example.com`.
```bash
git add README.md
git commit -m "fix"
git log --oneline               # ДО виправлення
git commit --amend -m "Add contact email to readme"
git log --oneline               # ПІСЛЯ виправлення (хеш коміту змінився)
```

## 2.4 Скасування давнього коміту
```bash
echo "temporary text" > temp.txt
git add temp.txt
git commit -m "Add temporary file"
git revert HEAD                 # відкриє редактор: збережіть і закрийте (або додайте --no-edit)
git log --oneline
ls                              # temp.txt відсутній
```
**Чому після revert два коміти, а не жодного?**
`git revert` не видаляє історію, а створює новий коміт, який виконує обернену зміну.
Тому в журналі лишаються `Add temporary file` і `Revert "Add temporary file"`.
Файл `temp.txt` після цього не існує: другий коміт його видалив.

**Питання: чим `git restore` відрізняється від `git revert`?**
`git restore` повертає файл у робочому каталозі до збереженого стану й назавжди відкидає незакомічені правки.
Його застосовують, коли зміну ще не закомічено і вона не потрібна.
`git revert` скасовує вже закомічену зміну новим комітом і не переписує історію,
тому безпечний для комітів, які вже вивантажені на GitHub.
