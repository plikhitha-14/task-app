# app.py

print("Welcome to Task Manager App 🚀")

def greet_user(name):
    return f"Hello, {name}!"

def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Invalid credentials"
