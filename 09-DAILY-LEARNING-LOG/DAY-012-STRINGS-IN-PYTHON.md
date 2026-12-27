# Day 12 – Strings in Python

**Date:** 8 December 2026  
**Status:** Completed  
**Subject:** Python Programming  
**Quiz Score:** 5/5

## 1. Today's Objective

Learn how to store, access, and manipulate text using Python strings.

## 2. Topics Learned

### What is a String?
- A string is a sequence of characters.
- Strings are written inside single or double quotation marks.
- Examples: `"Amal"`, `"India"`, `"Hello World"`.

### Creating Strings

```python
name = "Amal"
country = 'India'
```

### String Indexing
- Python indexing starts at 0.
- Positive indexing starts from the beginning.
- Negative indexing starts from the end.

```python
name = "Amal"

print(name[0])   # A
print(name[-1])  # l
```

### String Length

The `len()` function counts the characters in a string, including spaces.

```python
message = "Hello World"
print(len(message))
```

Output: `11`

### String Slicing

Slicing extracts a part of a string.

```python
word = "PROGRAMMING"

print(word[0:4])
```

Output: `PROG`

The ending index is excluded.

### Useful String Methods

| Method | Purpose |
|---|---|
| `upper()` | Converts to uppercase |
| `lower()` | Converts to lowercase |
| `strip()` | Removes surrounding whitespace |
| `replace()` | Replaces text |
| `find()` | Finds a substring's position |
| `split()` | Splits a string into a list |

### Joining Strings

The `+` operator joins strings.

```python
first_name = "Amal"
last_name = "Aji"

full_name = first_name + " " + last_name
print(full_name)
```

### F-Strings

F-strings insert variable values into text.

```python
name = "Amal"
age = 20

print(f"My name is {name} and I am {age} years old.")
```

### String Immutability

Strings are immutable. This means individual characters cannot be changed directly after a string is created.

A new string can be assigned to the variable.

## 3. Practical Completed

**File:** `day12.py`

```python
name = input("Enter your name: ")
city = input("Enter your city: ")

print("\n--- YOUR PROFILE ---")

print("Name:", name.upper())
print("City:", city.title())

print("Name length:", len(name))
print("First character:", name[0])
print(f"Hello {name}, welcome to Python!")
```

**Execution command:**

```powershell
py day12.py
```

## 4. Quiz Result

**Score: 5/5**

All five questions answered correctly.

## 5. Homework

- [x] Print a full name in uppercase.
- [x] Extract the first eight characters of a string.
- [x] Remove surrounding spaces.
- [x] Replace text inside a string.
- [x] Ask for a word and print its length.

## 6. Completion Record

- [x] Understand strings.
- [x] Learn indexing.
- [x] Learn negative indexing.
- [x] Practise slicing.
- [x] Learn string methods.
- [x] Understand f-strings.
- [x] Understand immutability.
- [x] Complete practical.
- [x] Complete quiz.
- [x] Complete homework.

## 7. Final Status

**DAY 12 SUCCESSFULLY COMPLETED**

Next lesson: **Day 13 – Error Handling in Python**

---

*Tech Mastery Programme: 5 December 2026 – 4 December 2030*