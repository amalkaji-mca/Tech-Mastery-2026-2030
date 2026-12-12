print("--- STUDENT RECORD SYSTEM ---")

name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter course: ")

with open("Raw_files/student_records.txt", "a") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Course: {course}\n")
    file.write("--------------------\n")

print("Student record saved successfully!")

with open("Raw_files/student_records.txt", "r") as file:
    print("\n--- SAVED RECORDS ---")
    print(file.read())