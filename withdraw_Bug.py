def withdraw(account, amount):
    if amount < 0:
        print("Invalid amount")

    account["balance"] -= amount

    if account["balance"] < 100:
        account["status"] = "inactive"

    return True


account = {
    "id": 123,
    "balance": 500,
    "status": "active"
}

withdraw(account, -50)
print(account)
