# Day 18 – Python Revision

**Date:** 29 December 2026  
**Subject:** Python  
**Status:** Completed  
**Quiz Score:** 8/10 (80%)

## 1. Learning Objective

Revise and strengthen the Python concepts learned on Days 16 and 17.

## 2. Topics Revised

### Python Lists
- Creating lists
- Positive and negative indexing
- Updating list elements
- Adding elements: `append()`, `insert()`, `extend()`
- Removing elements: `remove()`, `pop()`, `del`, `clear()`
- List length and searching methods
- `count()`, `index()`, `copy()`
- `sum()`, `min()`, `max()`
- `sort()` and `sorted()`
- Ascending and descending order

### Bubble Sort
- Understanding Bubble Sort
- Comparing neighbouring elements
- Swapping elements
- Nested loops
- Repeating passes until the list is sorted

### Searching Algorithms
- Linear Search
- Binary Search
- Difference between Linear Search and Binary Search
- Why Binary Search requires sorted data
- Understanding `low`, `high`, and `mid`
- Time complexity: O(n) and O(log n)

### Additional List Concepts
- Nested lists
- List slicing
- Reverse slicing
- List comprehension
- Aliasing
- Shallow copying using `copy()`

## 3. Revision Practicals

Completed:

1. List Operations
2. Bubble Sort
3. Linear Search and Binary Search
4. Student Records using Nested Lists

## 4. Revision Quiz

**Final Score: 8/10**

Correct answers: 8  
Incorrect answers: 2

### Mistake 1 – `pop()`

Question:

```python
numbers = [10, 20, 30, 40]
print(numbers.pop())
```

My answer: `10`

Correct answer: `40`

Explanation: `pop()` without an index removes and returns the last element. `pop(0)` removes the first element.

### Mistake 2 – Binary Search

Question: How many times can a list of 64 elements be halved to reach one element?

My answer: `4`

Correct answer: `6`

Explanation:

```text
64 → 32 → 16 → 8 → 4 → 2 → 1
```

Because:

2⁶ = 64

Binary Search repeatedly halves the search range.

## 5. Important Lessons

- `pop()` removes and returns an element.
- `sorted()` creates a new sorted list.
- `sort()` changes the original list.
- Bubble Sort compares neighbouring elements.
- Binary Search requires sorted data.
- List slicing can extract selected elements.
- Aliasing means two variables refer to the same list.
- `copy()` creates a separate top-level list.

## 6. Completion Checklist

- [x] Revised Python Lists
- [x] Revised list methods
- [x] Revised Bubble Sort
- [x] Revised Linear Search
- [x] Revised Binary Search
- [x] Revised nested lists
- [x] Revised slicing
- [x] Revised list comprehension
- [x] Revised aliasing and copying
- [x] Completed all revision practicals
- [x] Completed revision quiz

## 7. Final Result

**Day 18: Successfully Completed**

Quiz Score: 8/10 (80%)

Practical Status: Completed

Next Lesson: Day 19 – Python Tuples and Sets