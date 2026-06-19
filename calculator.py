# calculator.py
def divide(a, b):
    return a / b  # bug: no zero division check

def get_user_data(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id  # bug: SQL injection
    return query

def process_list(items):
    total = 0
    for i in range(len(items) + 1):  # bug: off-by-one error
        total += items[i]
    return total

password = "admin123"  # bug: hardcoded secret
API_KEY = "sk-abc123xyz"  # bug: hardcoded API key
