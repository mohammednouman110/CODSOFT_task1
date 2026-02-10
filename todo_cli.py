import json  # Used to read and write data in JSON format

# File where tasks will be stored
FILE = "tasks.json" 


def load_tasks():
    """
    Loads tasks from the JSON file.
    If the file does not exist, it returns an empty list.
    """
    try:
        with open(FILE, 'r') as f:
            return json.load(f)  # Read and convert JSON data to Python list
    except FileNotFoundError:
        return []  # Return empty list if file is not found
    

def save_tasks(tasks):
    """
    Saves the given list of tasks into the JSON file.
    """
    with open(FILE, 'w') as f:
        json.dump(tasks, f, indent=4)  # Write tasks neatly into file


def add_task(description):
    """
    Adds a new task with the given description.
    By default, the task is marked as not completed.
    """
    tasks = load_tasks()  # Load existing tasks
    tasks.append({"description": description, "completed": False})  # Add new task
    save_tasks(tasks)  # Save updated task list
    print(f'Task added: "{description}"')


def list_tasks():
    """
    Displays all tasks with their completion status.
    """
    tasks = load_tasks()  # Load tasks from file
    if not tasks:
        print("No tasks found.")
        return

    # Display tasks with numbering and status
    for idx, task in enumerate(tasks, 1):
        status = "✓" if task["completed"] else "✗"
        print(f"{idx}. [{status}] {task['description']}")


def complete_task(task_number):
    """
    Marks a task as completed based on its task number.
    """
    tasks = load_tasks()  # Load existing tasks

    if 0 < task_number <= len(tasks):
        tasks[task_number - 1]["completed"] = True  # Mark task as completed
        save_tasks(tasks)
        print(f'Task {task_number} marked as completed.')
    else:
        print("Invalid task number.")


def delete_task(task_number):
    """
    Deletes a task based on its task number.
    """
    tasks = load_tasks()  # Load existing tasks

    if 0 < task_number <= len(tasks):
        removed_task = tasks.pop(task_number - 1)  # Remove selected task
        save_tasks(tasks)
        print(f'Task deleted: "{removed_task["description"]}"')
    else:
        print("Invalid task number.")


# Main program loop
if __name__ == "__main__":
    while True:
        # Ask user for command input
        command = input(
            "Enter command (add:1/list:2/complete:3/delete:4/exit:5): "
        ).strip().lower()

        if command == "1":
            description = input("Enter task description: ")
            add_task(description)

        elif command == "2":
            list_tasks()

        elif command == "3":
            task_number = int(input("Enter task number to complete: "))
            complete_task(task_number)

        elif command == "4":
            task_number = int(input("Enter task number to delete: "))
            delete_task(task_number)

        elif command == "5":
            print("Exiting program...")
            break

        else:
            print("Unknown command.")