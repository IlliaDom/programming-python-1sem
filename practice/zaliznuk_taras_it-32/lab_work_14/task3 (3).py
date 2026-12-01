# Завдання 3. QR-код з вашими контактами
import qrcode

print("Tars Zaliznyuk, PZ-11")

# дані студента - латиницею
text = "Tars Zaliznyuk, PZ-11, tars.zaliznyuk@example.com"
image = qrcode.make(text)
image.save("contact.png")
print("saved: contact.png")
