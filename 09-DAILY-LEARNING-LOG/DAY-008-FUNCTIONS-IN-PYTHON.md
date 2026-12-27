# Day 8 – Functions in Python

## Objective
Learn how to create reusable blocks of code.

## Concepts Learned

### 1. What Is a Function?
A function is a reusable block of code designed to perform a particular task.

### 2. Creating a Function

```python
def welcome():
    print("Welcome to NYXARA")
```

`def` is the keyword used to define a function.

### 3. Calling a Function

```python
def welcome():
    print("Hello!")

welcome()
```

Defining a function does not automatically execute it. It must be called.

### 4. Parameters and Arguments

```python
def greet(name):
    print("Hello", name)

greet("Amal")
```

- Parameter: `name`
- Argument: `"Amal"`

A parameter is a placeholder. An argument is the actual value supplied to the function.

### 5. return Statement

```python
def add(a, b):
    result = a + b
    return result

answer = add(10, 20)
print(answer)
```

Output:

```text
30
```

### 6. print() vs return

| print() | return |
|---|---|
| Displays information | Sends a value back |
| Shows output | Provides a result for further use |

## Practical Completed

Created a student details function:

```python
def student_details(name, course):
    print("Student Name:", name)
    print("Course:", course)

student_details("Amal", "Integrated MCA")
```

Also practised a function to calculate a product total.

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed
- Extra challenge: Completed

## Completion Status
**Day 8 – Completed**

## Key Takeaway
Functions help programmers organize code, reuse instructions and divide large problems into smaller tasks.