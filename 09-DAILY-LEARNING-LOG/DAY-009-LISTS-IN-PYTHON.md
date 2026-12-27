# Day 9 – Lists in Python

## Objective
Learn how to store, access, add, remove and update multiple values using lists.

## Concepts Learned

### 1. What Is a List?
A list stores multiple values in one variable.

```python
shopping_list = ["Milk", "Bread", "Rice", "Eggs"]
```

Lists use square brackets `[]`.

### 2. Indexing
Python list indexing starts at zero.

```python
shopping_list = ["Milk", "Bread", "Rice"]

print(shopping_list[0])
print(shopping_list[2])
```

Output:

```text
Milk
Rice
```

### 3. append()
Adds an item to the end of a list.

```python
shopping_list.append("Apples")
```

### 4. remove()
Removes the first matching value.

```python
shopping_list.remove("Bread")
```

### 5. len()
Returns the number of items.

```python
print(len(shopping_list))
```

### 6. Updating Items

```python
shopping_list[1] = "Wheat Bread"
```

### 7. Using Lists with Loops

```python
shopping_list = ["Milk", "Bread", "Rice"]

for item in shopping_list:
    print(item)
```

## Practical Completed

Created a shopping product list program that:
- Printed products.
- Added a product.
- Printed the updated list.
- Counted the total products.

Also completed a student list challenge and a marks total/average challenge.

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed
- Extra challenge: Completed

## Completion Status
**Day 9 – Completed**

## Key Takeaway
Lists make it easy to store and manage multiple values together.