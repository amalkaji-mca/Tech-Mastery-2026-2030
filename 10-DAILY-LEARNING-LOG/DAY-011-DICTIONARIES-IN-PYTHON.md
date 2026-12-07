# Day 11 – Dictionaries in Python

## Objective
Learn how to store and manage information using key-value pairs.

## Concepts Learned

### 1. What Is a Dictionary?
A dictionary stores information as key-value pairs.

```python
student = {
    "name": "Amal",
    "age": 20,
    "course": "Integrated MCA",
    "country": "India"
}
```

Dictionaries use curly braces `{}`.

### 2. Keys and Values

| Key | Value |
|---|---|
| `"name"` | `"Amal"` |
| `"age"` | `20` |
| `"course"` | `"Integrated MCA"` |

Dictionary keys must be unique.

### 3. Accessing Values

```python
print(student["name"])
print(student["age"])
```

### 4. Safe Access with get()

```python
print(student.get("city", "Not available"))
```

`get()` returns a default value if the requested key does not exist.

### 5. Adding Information

```python
student["year"] = 1
```

### 6. Updating Information

```python
student["age"] = 21
```

### 7. Removing Information

```python
student.pop("country")
```

You can also use `del` to delete a dictionary entry.

### 8. Looping Through Dictionaries

```python
for key in student:
    print(key)
```

To access keys and values together:

```python
for key, value in student.items():
    print(key, ":", value)
```

### 9. List vs Dictionary

| Feature | List | Dictionary |
|---|---|---|
| Stores | Multiple values | Key-value pairs |
| Access | Index | Key |
| Example | `["Apple", "Mango"]` | `{"name": "Amal"}` |

## Practical Completed

Created a student record program that:
- Stored student information.
- Printed key-value pairs.
- Added a college year.
- Updated the student's age.
- Printed the updated record.

Also completed a product dictionary challenge and a mini student management challenge.

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed
- Extra challenge: Completed

## Completion Status
**Day 11 – Completed**

## Key Takeaway
Dictionaries are useful for storing structured information such as student records, product details and user profiles.