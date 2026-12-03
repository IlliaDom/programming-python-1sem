from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

font = "/System/Library/Fonts/Supplemental/Arial.ttf"
bold = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

pdfmetrics.registerFont(TTFont("ArialUA", font))
pdfmetrics.registerFont(TTFont("ArialUABold", bold))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="UA", fontName="ArialUA", fontSize=9, leading=13, spaceAfter=7))
styles.add(ParagraphStyle(name="TitleUA", fontName="ArialUABold", fontSize=16, leading=20, alignment=1, spaceAfter=15))
styles.add(ParagraphStyle(name="HeadUA", fontName="ArialUABold", fontSize=12, leading=16, spaceBefore=9, spaceAfter=6))

story = [
    Paragraph("Звіт з практичної роботи №23", styles["TitleUA"]),
    Paragraph("Тема: Абстрактні класи та інтерфейси", styles["HeadUA"]),
    Paragraph("<b>Мета:</b> навчитися створювати абстрактні класи та реалізовувати їхні методи в дочірніх класах.", styles["UA"]),
    Paragraph("Хід виконання роботи", styles["HeadUA"]),
    Paragraph("<b>Завдання 1.</b> Створено абстрактний клас Exporter на основі ABC. Методи export() та extension() оголошені абстрактними. Метод target() формує назву файлу з потрібним розширенням. Перевірено помилку TypeError під час створення об'єкта абстрактного класу.", styles["UA"]),
    Paragraph("<b>Завдання 2.</b> Створено CsvExporter, JsonExporter і TxtExporter. Реалізовано експорт 12 записів у CSV, JSON і TXT.", styles["UA"]),
    Paragraph("<b>Завдання 3.</b> Перевірено помилку для неповного IncompleteHtmlExporter. Реалізовано HtmlExporter, який створює HTML-таблицю витрат.", styles["UA"]),
    Paragraph("<b>Завдання 4.</b> Реалізовано вибір формату через аргумент командного рядка. Невідомий формат виводить список доступних форматів і завершує програму з кодом 2.", styles["UA"]),
    Paragraph("Результати запуску", styles["HeadUA"]),
    Paragraph("<b>task2.py:</b> report.csv, report.json, report.txt — по 12 записів.", styles["UA"]),
    Paragraph("<b>task3.py:</b> виведено TypeError для неповного класу; створено report.html — 12 записів.", styles["UA"]),
    Paragraph("<b>task4.py json:</b> user_report.json — 12 записів.", styles["UA"]),
    Paragraph("<b>task4.py xml:</b> Невідомий формат. Доступні: csv, json, txt, html. Код завершення: 2.", styles["UA"]),
    Paragraph("Контрольні питання", styles["HeadUA"]),
    Paragraph("<b>1. Чим абстрактний клас відрізняється від звичайного?</b><br/>Він задає спільні правила для дочірніх класів і не може бути створений напряму, якщо має нереалізовані абстрактні методи.", styles["UA"]),
    Paragraph("<b>2. Як оголосити абстрактний метод у Python?</b><br/>Імпортувати ABC та abstractmethod з модуля abc, успадкувати клас від ABC і використати декоратор @abstractmethod.", styles["UA"]),
    Paragraph("<b>3. Чому не можна створити об'єкт абстрактного класу?</b><br/>Тому що він може містити методи без реалізації. Спочатку їх потрібно реалізувати в дочірньому класі.", styles["UA"]),
    Paragraph("<b>4. Що буде, якщо дочірній клас не реалізує всі абстрактні методи?</b><br/>Він залишиться абстрактним, а спроба створити його об'єкт викличе TypeError.", styles["UA"]),
    Paragraph("<b>5. Як абстрактні класи пов'язані з Open/Closed?</b><br/>Можна додавати нові класи-експортери, не змінюючи базовий клас і код, який використовує його інтерфейс. Це відповідає принципу відкритості для розширення та закритості для модифікації.", styles["UA"]),
    Paragraph("Висновок", styles["HeadUA"]),
    Paragraph("Створено абстрактний клас Exporter і чотири реалізації експортерів. Реалізовано збереження даних у CSV, JSON, TXT та HTML, а також вибір формату через командний рядок.", styles["UA"]),
]

doc = SimpleDocTemplate("lab_work_23_report.pdf", pagesize=A4,
                        rightMargin=18*mm, leftMargin=18*mm,
                        topMargin=16*mm, bottomMargin=16*mm)
doc.build(story)
print("PDF-звіт створено: lab_work_23_report.pdf")
