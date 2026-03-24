print("Welcome to Task Manager App 🚀")

def greet_user(name):
    return f"Hello, {name}!"

# Login Feature
def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Invalid credentials"

# Task Feature
tasks = []

def add_task(task):
    tasks.append(task)
    return "Task added"

def view_tasks():
    return tasks
