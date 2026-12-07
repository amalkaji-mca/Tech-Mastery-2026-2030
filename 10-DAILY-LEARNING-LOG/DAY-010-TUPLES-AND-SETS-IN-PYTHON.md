# Day 10 – Tuples and Sets in Python

## Objective
Understand tuples and sets, and learn how they differ from lists.

## Concepts Learned

### 1. Tuples
A tuple is a collection of values that cannot be changed after creation.

```python
student = ("Amal", 101, 2026)

print(student)
```

Tuples use parentheses `()`.

### 2. Indexing Tuples

```python
student = ("Amal", 101, 2026)

print(student[0])
print(student[1])
```

Tuples support indexing just like lists.

### 3. Immutability
Immutable means that a value or collection cannot be changed after creation.

Trying to update an existing tuple item raises a `TypeError`.

### 4. Sets
A set is a collection of unique values.

```python
languages = {"Python", "Java", "Python", "C"}

print(languages)
```

Duplicate values are automatically removed.

### 5. Set Rules
- Sets do not store duplicate values.
- Sets are unordered.
- Sets do not support indexing.
- Sets are mutable.

### 6. Adding Items

```python
languages.add("C++")
```

### 7. Removing Items

```python
languages.remove("Java")
```

`remove()` raises an error if the item is missing. `discard()` can be used when a missing item should not cause an error.

### 8. Comparing Collections

| Feature | List | Tuple | Set |
|---|---|---|---|
| Brackets | `[]` | `()` | `{}` |
| Ordered | Yes | Yes | No |
| Duplicates | Allowed | Allowed | Not allowed |
| Changeable | Yes | No | Yes |

## Practical Completed

Created a program containing:
- A list of fruits.
- A tuple of student information.
- A set of programming languages.

Practised adding and removing values and attempting to modify a tuple.

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed
- Extra challenge: Completed

## Completion Status
**Day 10 – Completed**

## Key Takeaway
Choose a collection based on the type of data and how it needs to be managed.