price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Total amount:", total)
discount = 20
final_amount = total - discount

print("After discount:", final_amount)