shopping_cart = {
    "notebook": 12.5,
    "pen": 3.0,
    "ruler": 4.5,
}

total = 0

for item, price in shopping_cart.items():
    print(f"{item}: {price:.2f}")
    total += price

print("-" * 20)
print(f"Total: {total:.2f}")
