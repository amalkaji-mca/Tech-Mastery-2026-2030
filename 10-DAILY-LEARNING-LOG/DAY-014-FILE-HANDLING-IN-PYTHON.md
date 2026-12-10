# Day 14 – File Handling in Python

**Date:** 10 December 2026  
**Status:** Completed  
**Quiz Score:** 5/5

## Learning Objective

Understand how Python creates, writes, reads, and updates files so that information remains saved even after a program closes.

## 1. What I Learned

### File Handling

File handling allows a Python program to store information permanently in files.

Examples:
- `.txt` – Text files
- `.csv` – Spreadsheet-style data
- `.json` – Structured data
- `.pdf` – Documents

### Opening Files

Python uses `open()` to open a file.

```python
open("notes.txt", "r")
```

### File Modes

| Mode | Purpose |
|---|---|
| `r` | Read an existing file |
| `w` | Write; creates or overwrites a file |
| `a` | Append content at the end |
| `x` | Create a new file; raises an error if it exists |

**Important:** `w` can erase existing content. Use it carefully.

### Reading and Writing

- `write()` saves content.
- `read()` reads the file's content.
- `close()` closes an opened file.

### Using `with open()`

```python
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
```

Python automatically closes the file when the `with` block finishes.

### Reading Line by Line

```python
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())
```

### Handling Missing Files

```python
try:
    with open("notes.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found!")
```

## 2. Practical Work

### Student Record System

File: `day14.py`

```python
print("--- STUDENT RECORD SYSTEM ---")

name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter course: ")

with open("student_records.txt", "a") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Course: {course}\n")
    file.write("--------------------\n")

print("Student record saved successfully!")

with open("student_records.txt", "r") as file:
    print("\n--- SAVED RECORDS ---")
    print(file.read())
```

### Reading Records Safely

```python
try:
    with open("student_records.txt", "r") as file:
        for line in file:
            print(line.strip())

except FileNotFoundError as e:
    print("File not found", e)
```

**Practical status:** Completed.

## 3. Quiz Results

**Score: 5/5 – 100%**

All five questions answered correctly.

Topics tested:
1. `FileNotFoundError`
2. Python file modes
3. Reading files line by line
4. Exclusive file creation using `x`
5. Difference between read mode and file creation

## 4. Homework

- [x] Create a personal profile text file.
- [x] Read and display saved information.
- [x] Append new information to an existing file.
- [x] Handle `FileNotFoundError`.
- [x] Build a mini notes application.
- [x] Complete the practical challenge.

**Homework status:** Completed.

## 5. Key Takeaways

1. Files help programs save information permanently.
2. `open()` opens a file.
3. `r`, `w`, `a`, and `x` have different purposes.
4. `with open()` automatically closes files.
5. `try` and `except` help handle file errors.
6. `FileNotFoundError` occurs when a requested file does not exist.

## 6. Completion Record

| Activity | Result |
|---|---|
| Concepts | Completed |
| Practical | Completed |
| Homework | Completed |
| Quiz | 5/5 |
| Overall | Completed |

**Day 14 successfully completed.**

**Next Lesson:** Day 15 – Modules and Imports in Python.
