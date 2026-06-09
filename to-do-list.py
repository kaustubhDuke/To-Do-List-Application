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


# Function to mark a task as completed

def mark_completed():
    view_tasks()
    try:
        task_num = int(input("Enter the task number to mark as completed: ")) - 1
        if 0 <= task_num < len(tasks):
            tasks[task_num]['completed'] = True
            print(f"Task '{tasks[task_num]['description']}' marked as completed!")
        else:
            print("Invalid input. Please enter a number.")
    
    except ValueError:
        print("Invalid input. Please enter a number.")


# Function to update a task

def update_task():
    view_tasks()
    try:
        task_num = int(input("Enter the task number to update: ")) - 1
        if 0 <= task_num < len(tasks):
            description = input("Enter new task  description (press Enter to skip): ")
            due_date = input("Enter new due date (press Enter to skip): ")

            if description:
                tasks[task_num]["description"] = description
            if due_date:
                tasks[task_num]["due_date"] = due_date

            print(f"Task'{tasks[task_num]['description']}' updated successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")



# Function to delete a task

def delete_task():
    view_tasks()
    try:
        task_num = int(input("Enter the task number to delete: ")) - 1
        if 0 <= task_num < len(tasks):
            removed_task = tasks.pop(task_num)
            print(f"Task '{removed_task['description']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid inout. Please enter a number.")


# Function to save tasks to a file

def save_to_file():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(f"{task['description']}, {task['due_date']}, {task['completed']}\n")
    print("Tasks saved to file!")


# Function to load tasks from a file

def load_from_file():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt","r") as file:
            for line in  file:
                description, due_date, completed = line.strip().split(",")
                tasks.append({"description": description, "due_date": due_date, "completed": completed == "True"})
        print("Tasks loaded from file!")
    else:
        print("No saved tasks found.")


# Main Program Loop

def main():
    while True:
        menu()
        choice = input("Choose an option: ")
        match choice:
            case '1':
                add_task()
            case '2':
                view_tasks()
            case '3':
                mark_completed()
            case '4':
                update_task()
            case '5':
                delete_task()
            case '6':
                save_to_file()
            case '7':
                load_from_file()
            case '8':
                print("Goodbye!")
                break
            case _:
                print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()