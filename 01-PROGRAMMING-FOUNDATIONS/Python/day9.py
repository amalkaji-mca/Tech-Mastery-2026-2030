products = ["Rice", "Milk", "Bread"]

print("My Products:")
for product in products:
    print(product)

products.append("Eggs")

print("Updated Products:")
for product in products:
    print(product)

print("Total products:", len(products))