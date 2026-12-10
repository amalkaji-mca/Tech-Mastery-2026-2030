# Day 13 – Error Handling in Python

**Date:** 10 December 2026  
**Status:** Completed  
**Subject:** Python Programming  
**Quiz Score:** 5/5

## 1. Today's Objective

Learn how to detect and handle errors in Python so programs can respond safely instead of unexpectedly stopping.

## 2. Topics Learned

### What is an Exception?

An exception is an error that occurs while a program is running and interrupts its normal execution.

Common Python exceptions:

| Exception | Meaning |
|---|---|
| `ValueError` | A value has an incorrect format |
| `TypeError` | An operation uses an incompatible type |
| `ZeroDivisionError` | Dividing a number by zero |
| `IndexError` | Accessing an invalid index |
| `KeyError` | Accessing a missing dictionary key |
| `FileNotFoundError` | Trying to open a file that does not exist |

### Try and Except

- `try`: Contains code that might cause an exception.
- `except`: Handles a matching exception.

```python
try:
    number = int(input("Enter a number: "))
    print("Your number is:", number)

except ValueError:
    print("Please enter a valid number.")
```

### Multiple Except Blocks

Different exceptions can be handled separately.

```python
try:
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))

    result = number1 / number2

    print("Result:", result)

except ValueError:
    print("Please enter numbers only.")

except ZeroDivisionError:
    print("You cannot divide by zero.")
```

### Else Block

The `else` block executes when no exception occurs in the `try` block.

```python
try:
    age = int(input("Enter your age: "))

except ValueError:
    print("Invalid age.")

else:
    print("Your age is:", age)
```

### Finally Block

The `finally` block normally executes whether an exception occurs or not. It is useful for cleanup operations.

```python
try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Invalid input.")

finally:
    print("Program finished.")
```

### Raise Statement

The `raise` statement deliberately creates an exception.

```python
age = int(input("Enter your age: "))

if age < 0:
    raise ValueError("Age cannot be negative.")

print("Age:", age)
```

## 3. Practical Completed – Safe Calculator

**File:** `day13.py`

```python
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
```

**Execution command:**

```powershell
py day13.py
```

Tested different inputs, including invalid numbers, invalid operators, and division by zero.

## 4. Quiz Result

**Score: 5/5**

All five questions answered correctly.

## 5. Homework

- [x] Handle `ValueError` when accepting numbers.
- [x] Handle `ZeroDivisionError` in division.
- [x] Practise `try`, `except`, and `else`.
- [x] Practise `try`, `except`, and `finally`.
- [x] Use `raise` to reject negative ages.

## 6. Completion Record

- [x] Understand exceptions.
- [x] Learn `try` and `except`.
- [x] Understand multiple exception types.
- [x] Learn `else`.
- [x] Learn `finally`.
- [x] Understand `raise`.
- [x] Complete safe calculator practical.
- [x] Complete quiz.
- [x] Complete homework.

## 7. Final Status

**DAY 13 SUCCESSFULLY COMPLETED**

Next lesson: **Day 14 – File Handling in Python**

---

*Tech Mastery Programme: 5 December 2026 – 4 December 2030*