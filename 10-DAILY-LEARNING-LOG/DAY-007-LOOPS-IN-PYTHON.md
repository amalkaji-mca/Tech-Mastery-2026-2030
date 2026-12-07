# Day 7 – Loops in Python

## Objective
Understand how to repeat instructions automatically using loops.

## Concepts Learned

### 1. What Is a Loop?
A loop repeats a block of code.

Python has two commonly used loops:

- `for`
- `while`

### 2. for Loop

```python
for i in range(5):
    print("Hello")
```

This prints Hello five times.

### 3. range()

| Code | Values |
|---|---|
| `range(3)` | 0, 1, 2 |
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 5)` | 1, 2, 3, 4 |
| `range(2, 11, 2)` | 2, 4, 6, 8, 10 |

The stopping value is excluded.

### 4. while Loop

```python
number = 1

while number <= 5:
    print(number)
    number = number + 1
```

A while loop repeats while its condition remains true.

### 5. Infinite Loop
A loop that never stops because its condition never becomes false is called an infinite loop.

### 6. break
`break` immediately stops a loop.

### 7. continue
`continue` skips the current repetition and moves to the next one.

## Practical Completed

Created a program to print numbers from 1 to 10.

```python
for number in range(1, 11):
    print(number)
```

Also practised printing even numbers and multiplication tables.

## Assessment
- Quiz: 5/5
- Homework: Completed
- Practical: Completed
- Extra challenge: Completed

## Completion Status
**Day 7 – Completed**

## Key Takeaway
Loops reduce repeated code and allow programs to process many values automatically.