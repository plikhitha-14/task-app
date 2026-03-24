# app.py

print("Welcome to Task Manager App 🚀")

def greet_user(name):
    return f"Hello, {name}!"

tasks = []

def add_task(task):
    tasks.append(task)
    return "Task added"

def view_tasks():
    return tasks
