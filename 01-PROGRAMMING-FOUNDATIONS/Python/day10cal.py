# 1. A list containing five shopping products
shopping_list = ["Milk", "Bread", "Eggs", "Apples", "Coffee"]

# 2. A tuple containing your name, course, and college year
student_info = ("Aarav", "Computer Science", "2nd Year")

# 3. A set containing five programming languages (including duplicates)
languages = {"Python", "Java", "C++", "Python", "Java"}

# Print all three initial collections
print("--- Initial Collections ---")
print("Shopping List:", shopping_list)
print("Student Info:", student_info)
print("Languages Set:", languages)

# Add one product to the list
shopping_list.append("Butter")

# Add one language to the set
languages.add("JavaScript")

# Print the updated collections
print("\n--- Updated Collections ---")
print("Updated Shopping List:", shopping_list)
print("Updated Languages Set:", languages)

# Try changing the first tuple item
print("\n--- Attempting to Modify Tuple ---")
try:
    student_info[0] = "Rohan"
except TypeError as e:
    print("Error observed:", e)
