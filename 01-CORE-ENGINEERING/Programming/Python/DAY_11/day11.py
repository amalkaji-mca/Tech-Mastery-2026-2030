student = {
    "name": "Amal",
    "age": 20,
    "course": "Integrated MCA"
}

print("STUDENT RECORD")

for key, value in student.items():
    print(key, ":", value)

student["college_year"] = 1
student["age"] = 21

print("UPDATED RECORD")

for key, value in student.items():
    print(key, ":", value)