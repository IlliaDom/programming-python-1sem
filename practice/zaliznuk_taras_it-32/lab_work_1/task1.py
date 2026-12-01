# Personalized greeting program
name = "Taras"
surname = "Zalizniuk"
group = "IT-32"
birth_year = 2007
current_year = 2026

age = current_year - birth_year
full_name = name + " " + surname

print("Hello, world!")
print("My name is", full_name)
print("Group:", group)
print("I am", age, "years old")
print("Letters in my full name:", len(full_name))
print("Loud version:", full_name.upper())
