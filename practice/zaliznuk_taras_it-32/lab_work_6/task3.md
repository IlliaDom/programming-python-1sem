# Завдання 3. Публікація на GitHub

## SSH-ключ
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
cat ~/.ssh/id_ed25519.pub
```
Скопіюйте ключ: GitHub -> Settings -> SSH and GPG keys -> New SSH key.
```bash
ssh -T git@github.com           # знімок: Hi <login>! You've successfully authenticated...
```

## Репозиторій
На GitHub: New repository -> назва `python-practice-petrenko`, Public,
БЕЗ README, .gitignore та ліцензії.
```bash
git remote add origin git@github.com:<login>/python-practice-petrenko.git
git remote -v                   # знімок
git push -u origin main
```
Перевірте в браузері вкладку Commits і те, що `__pycache__` відсутній.

## Перевірка авторства
```bash
git config user.name
git config user.email           # має збігатися з поштою акаунта GitHub
git config --global user.email "your.email@example.com"   # якщо не збігається
```
Зробіть новий коміт (наприклад, дрібна правка README), `git push`, відкрийте коміт
на GitHub: має бути ваш аватар і посилання на профіль.
Старі коміти зберігають стару пошту - це нормально.

**Питання: що буде, якщо видалити каталог проєкту на комп'ютері? А якщо видалити репозиторій на GitHub?**
Якщо видалити локальний каталог, віддалений репозиторій на GitHub не зміниться,
і його можна знову отримати через `git clone`.
Якщо видалити репозиторій на GitHub, локальний лишиться з повною історією,
але `git push` перестане працювати, бо `origin` вказує на неіснуючий адрес.
Можна створити новий репозиторій і знову виконати `git remote add` та `git push`.
