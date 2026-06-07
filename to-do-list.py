import os

tasks = []

def menu():
    print("\n--- To-Do List Application ---")
    print("1. Add new task")
    print("2. View all tasks")
    print("3. Mark task as completed")
    print("4. Update task")
    print("5. Delete task")
    print("6. Save tasks to file")
    print("7. Load tasks from file")
    print("8. Exit")


# Function to add a new task

def add_task():
    description = input("Enter task description: ")
    due_date = input("Enter due date (DD/MM/YYYY): ")
    tasks.append({"descrition": description, "due_date": due_date, "completed": False})
    print(f"Task'{description}' added successfully!")


# Function to view all tasks

def view_tasks():
    if tasks:
        print("\n--- All Tasks---")
        for i, task in enumerate(tasks, 1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}.{task['description']} | Due: {task['due_date']} | Status: {status}")
    else:
        print("No tasks available.")


