# 1. Start with three student names
students = ["Aarav", "Meera", "Rohan"]

# 2. Print all student names using a loop
print("Initial student list:")
for student in students:
    print(student)

# 3. Add one new student
students.append("Priya")

# 4. Remove one existing student
students.remove("Meera")

# 5. Print the updated list
print("\nUpdated student list:")
print(students)

# 6. Display the total number of students
print("Total number of students:", len(students))
