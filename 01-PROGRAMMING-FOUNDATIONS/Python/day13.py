print("--- SAFE CALCULATOR ---")

try:
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))

    operator = input("Enter operator (+, -, *, /): ")

    if operator == "+":
        result = number1 + number2

    elif operator == "-":
        result = number1 - number2

    elif operator == "*":
        result = number1 * number2

    elif operator == "/":
        result = number1 / number2

    else:
        raise ValueError("Invalid operator.")

except ValueError as error:
    print("Input error:", error)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

else:
    print("Answer:", result)

finally:
    print("Calculator closed.")