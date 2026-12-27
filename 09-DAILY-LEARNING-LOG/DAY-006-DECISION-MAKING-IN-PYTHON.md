# Day 6 – Decision Making in Python

## Objective
Learn how programs make decisions based on conditions.

## Concepts Learned

### 1. if Statement

```python
age = 18

if age >= 18:
    print("Eligible")
```

The code inside `if` runs when its condition is true.

### 2. else Statement

```python
age = 16

if age >= 18:
    print("Adult")
else:
    print("Minor")
```

`else` runs when the `if` condition is false.

### 3. elif Statement

`elif` means "else if". It checks another condition when previous conditions are false.

```python
mark = 80

if mark >= 90:
    print("Grade A")
elif mark >= 75:
    print("Grade B")
else:
    print("Grade C")
```

### 4. Indentation
Indentation means spaces at the beginning of a line.

Python uses indentation to identify which statements belong inside a block.

### 5. Nested if
An `if` statement inside another `if` statement is called a nested if.

### 6. Multiple Conditions
The `and` and `or` operators allow programs to check multiple conditions.

## Practical Completed

Created an age eligibility checker and a grade calculator.

```python
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible")
else:
    print("You are not eligible")
```

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed

## Completion Status
**Day 6 – Completed**

## Key Takeaway
Decision-making allows programs to choose different actions depending on conditions.