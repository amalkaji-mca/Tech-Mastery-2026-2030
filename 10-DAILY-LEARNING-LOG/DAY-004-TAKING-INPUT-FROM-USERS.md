# Day 4 – Taking Input from Users in Python

## Objective
Learn how programs receive information from users and convert input into different data types.

## Concepts Learned

### 1. The input() Function
`input()` receives information entered by a user.

```python
name = input("Enter your name: ")
print(name)
```

### 2. Important Rule
Python's `input()` returns a string by default.

For example:

```python
number = input("Enter a number: ")
```

Even if the user enters `10`, Python receives `"10"` as text.

### 3. Type Conversion

| Function | Purpose |
|---|---|
| `int()` | Converts to integer |
| `float()` | Converts to decimal number |
| `str()` | Converts to string |
| `bool()` | Converts to Boolean |

### 4. String Concatenation

```python
print("10" + "20")
```

Output:

```text
1020
```

This happens because both values are strings.

## Practical Completed

Created an addition calculator:

```python
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

result = number1 + number2

print("Answer:", result)
```

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed

## Completion Status
**Day 4 – Completed**

## Key Takeaway
User input allows programs to interact with people. Type conversion allows the program to work with the input correctly.