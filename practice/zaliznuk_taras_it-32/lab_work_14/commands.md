# П14. Команди для виконання та відповіді на питання

Усе виконуйте в каталозі `lab32` (Linux/macOS). У Windows активація: `.venv\Scripts\activate`.
Вивід кожної команди вставляйте у звіт (PDF).

## Завдання 1. Віртуальне середовище
```bash
python3 -m venv .venv
source .venv/bin/activate
which python                                   # шлях до lab32/.venv/bin/python
python -c "import sys; print(sys.prefix)"      # шлях до lab32/.venv
pip list                                       # у чистому середовищі лише pip
deactivate
which python                                   # тепер системний Python
```

## Завдання 2. tabulate
```bash
source .venv/bin/activate
pip install tabulate
python3 task2.py                               # працює
deactivate
python3 task2.py                               # ModuleNotFoundError (без .venv; якщо tabulate
                                               # не стоїть у системному Python - це і є очікуваний результат)
```

## Завдання 3. QR-код
```bash
source .venv/bin/activate
pip install "qrcode[pil]"
python3 task3.py                               # створить contact.png
```
Відскануйте `contact.png` телефоном і перевірте текст.

## Завдання 4. Фіксація та відтворення
```bash
pip freeze > requirements.txt
cat requirements.txt
cd ..
mkdir lab32_copy
cp -r lab32/task2.py lab32/data lab32/requirements.txt lab32_copy/
cd lab32_copy
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 task2.py
pip show tabulate                              # версія, ліцензія (License), розташування (Location)
pip freeze                                     # порівняйте з freeze у lab32
```
**Чому в requirements.txt більше пакетів, ніж встановлено вручну?**
`pip freeze` виводить усі встановлені пакети, зокрема залежності залежностей.
Наприклад, `qrcode[pil]` тягне за собою Pillow та інші пакети, які ви самі не встановлювали.

## Завдання 5. Оновлення та видалення
```bash
cd ../lab32 && source .venv/bin/activate
pip install "tabulate==0.8.10"
python -c "import tabulate; print(tabulate.__version__)"   # 0.8.10
pip install --upgrade tabulate
python -c "import tabulate; print(tabulate.__version__)"   # нова версія
pip uninstall -y qrcode
python3 task3.py                               # ModuleNotFoundError: No module named 'qrcode'
```
Якщо `tabulate.__version__` недоступний у новій версії, використайте `pip show tabulate`.

## Git (.venv не додається)
`.gitignore` уже містить рядок `.venv/`.

## Контрольні запитання
1. **Навіщо venv і що буде, якщо ставити все в системний Python?**
   Віртуальне середовище ізолює залежності кожного проєкту. У системному Python різні проєкти
   конфліктують за версії пакетів, система засмічується, можуть зламатися системні інструменти,
   що використовують цей Python, а відтворити середовище на іншому комп'ютері складно.
2. **Як переконатися, що активоване потрібне середовище?**
   Перед командним рядком з'являється `(.venv)`, `which python` і `sys.prefix` вказують на `lab32/.venv`,
   `pip -V` показує шлях усередині `.venv`.
3. **`pip freeze` проти `pip list`.**
   `pip list` - таблиця встановлених пакетів для читання людиною. `pip freeze` виводить їх у форматі
   `назва==версія`, придатному для збереження у `requirements.txt` і наступного `pip install -r`.
4. **Чому `.venv` не додають до репозиторію, а `requirements.txt` додають?**
   `.venv` великий, залежить від ОС і шляхів і легко відтворюється. `requirements.txt` - невеликий текстовий
   опис залежностей, за яким будь-хто створить таке саме середовище.
5. **`tabulate==0.9.0` проти `tabulate>=0.9`.**
   `==` фіксує точну версію, тож середовище відтворюється однаково. `>=` дозволяє будь-яку версію
   від 0.9 і новішу, тому нова версія може змінити поведінку програми.
6. **Ризики неперевіреного джерела.**
   Шкідливий код (крадіжка даних, бекдори), підроблені пакети з майже такою ж назвою (typosquatting),
   скомпрометовані оновлення. Зменшити ризик: ставити лише з офіційного PyPI, перевіряти назву, автора,
   репозиторій і популярність пакета, фіксувати версії, працювати у віртуальному середовищі й не
   використовувати права адміністратора.
