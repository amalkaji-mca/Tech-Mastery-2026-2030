name = input("Enter your name: ")
city = input("Enter your city: ")

print("\n--- YOUR PROFILE ---")

print("Name:", name.upper())
print("City:", city.title())

print("Name length:", len(name))
print("First character:", name[0])
print(f"Hello {name}, welcome to Python!")