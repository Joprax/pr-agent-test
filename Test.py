def login_user(users, username, password):
    for user in users:
        if user["username"] == username:
            if user["password"] == password:
                print("Login successful")

            return True

    return False


users = [
    {"username": "alice", "password": "secret123"},
    {"username": "bob", "password": "password456"}
]

print(login_user(users, "alice", "wrong_password"))
