# Create a product dictionary
product = {
    "name": "Wireless Mouse",
    "price": 500,
    "quantity": 4,
    "category": "Electronics"
}

# 1. Print all product information
print("Initial Product Information:")
for key, value in product.items():
    print(f"{key.capitalize()}: {value}")

# 2. Update the price
product["price"] = 600

# 3. Add a new key called "brand"
product["brand"] = "Logitech"

# 4. Remove the category
product.pop("category")

# 5. Print the updated dictionary
print("\nUpdated Product Dictionary:")
print(product)

# 6. Calculate the total value using price × quantity
total_value = product["price"] * product["quantity"]
print("\nTotal Stock Value:", total_value)
