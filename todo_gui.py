import tkinter as tk              # Tkinter library for GUI
from tkinter import messagebox    # Message boxes (alerts)
import json                       # For reading/writing JSON files

# File where tasks are stored
FILE = "tasks.json"

# ---------- File Handling ----------

def load_tasks():
    """
    Loads tasks from the JSON file.
    If the file does not exist, returns an empty list.
    """
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """
    Saves the given list of tasks into the JSON file.
    """
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# ---------- Task Functions ----------

def add_task():
    """
    Adds a new task from the entry box.
    Shows error if the description is empty.
    """
    description = task_entry.get()

    if description == "":
        messagebox.showerror("Error", "Enter task description")
        return

    tasks = load_tasks()
    tasks.append({"description": description, "completed": False})
    save_tasks(tasks)

    task_entry.delete(0, tk.END)   # Clear input field
    list_tasks()                   # Refresh task list
    messagebox.showinfo("Success", "Task added")


def list_tasks():
    """
    Displays all tasks in the Listbox with status.
    """
    task_list.delete(0, tk.END)    # Clear Listbox
    tasks = load_tasks()

    if not tasks:
        task_list.insert(tk.END, "No tasks available")
        return

    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        task_list.insert(tk.END, f"{i}. [{status}] {task['description']}")


def complete_task():
    """
    Marks a selected task as completed using task number.
    """
    try:
        task_no = int(number_entry.get())
        tasks = load_tasks()

        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]["completed"] = True
            save_tasks(tasks)
            list_tasks()
            messagebox.showinfo("Success", "Task marked as completed")
        else:
            messagebox.showerror("Error", "Invalid task number")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


def delete_task():
    """
    Deletes a selected task using task number.
    """
    try:
        task_no = int(number_entry.get())
        tasks = load_tasks()

        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            save_tasks(tasks)
            list_tasks()
            messagebox.showinfo("Deleted", f"Deleted: {removed['description']}")
        else:
            messagebox.showerror("Error", "Invalid task number")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


# ---------- GUI Setup ----------

root = tk.Tk()                    # Create main window
root.title("To-Do List (GUI)")    # Window title
root.geometry("550x400")          # Window size

# Task description input
tk.Label(root, text="Task Description").pack()
task_entry = tk.Entry(root, width=50)
task_entry.pack(pady=5)

# Add task button
tk.Button(root, text="Add Task", command=add_task).pack(pady=5)

# Task number input
tk.Label(root, text="Task Number").pack()
number_entry = tk.Entry(root, width=10)
number_entry.pack(pady=5)

# Buttons for complete and delete
tk.Button(root, text="Complete Task", command=complete_task).pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task).pack(pady=5)

# Listbox to display tasks
task_list = tk.Listbox(root, width=70)
task_list.pack(pady=10)

# Load tasks when app starts
list_tasks()

# Run the GUI
root.mainloop()
print("Invalid command. Please try again.")
