# Завдання 1. Локальний репозиторій і перші коміти

Замініть petrenko / Ivan Petrenko / PZ-11 на свої дані.

```bash
mkdir python-practice-petrenko
cd python-practice-petrenko
git init
```

Покладіть у каталог файл `README.md` (є в архіві), потім:

```bash
git status                      # у виводі є слово Untracked - зробіть знімок
git add README.md
git commit -m "Add readme with student info"

mkdir practice3 practice4 practice5
# скопіюйте свої розв'язки в practice3, practice4, practice5

git add practice3
git commit -m "Add practice 3 solution"
git add practice4
git commit -m "Add practice 4 loop tasks"
git add practice5
git commit -m "Add practice 5 functions"

git log --oneline               # знімок
```

**Питання: чому чотири коміти краще за один `Add all my work`?**
Кожен коміт - одна логічна зміна з зрозумілим повідомленням, тому історію легко читати.
Окремий коміт можна скасувати або знайти в ньому помилку, не чіпаючи решту роботи.
Видно, як проєкт розвивався крок за кроком, а не один великий незрозумілий шматок.
