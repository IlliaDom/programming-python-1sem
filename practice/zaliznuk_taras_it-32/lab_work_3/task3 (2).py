# Завдання 3. Калькулятор з вибором операції
print("Ivan Petrenko, PZ-11")

first = float(input("Enter the first number: "))
operation = input("Enter an operation (+, -, *, /, //, %, **): ").strip()
second = float(input("Enter the second number: "))

if operation not in ("+", "-", "*", "/", "//", "%", "**"):
    print("Unknown operation, no calculation performed")
else:
    # Перевірка ділення на нуль
    if operation in ("/", "//", "%") and second == 0:
        print("Error: division by zero is not allowed")
    else:
        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        elif operation == "/":
            result = first / second
        elif operation == "//":
            result = first // second
        elif operation == "%":
            result = first % second
        else:
            result = first ** second
        print(f"{first} {operation} {second} = {result:.4f}")
