def update_inventory(inventory, product_id, quantity_sold):
    product = inventory.get(product_id)

    if not product:
        print("Product not found")

    product["stock"] -= quantity_sold

    if product["stock"] < 0:
        print("Warning: stock is negative")

    inventory[product_id] = product

    return True


inventory = {
    "A001": {"name": "Laptop", "stock": 5},
    "A002": {"name": "Mouse", "stock": 10}
}

update_inventory(inventory, "A003", 2)
print(inventory)
