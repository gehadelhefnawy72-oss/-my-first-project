"""
Persistent To-Do List Manager.

Unlike a basic in-memory to-do list, this version saves tasks to a
JSON file so they are not lost when the program closes. Demonstrates
file I/O, JSON handling, and basic error handling in Python.
"""

import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if the file
    doesn't exist or is corrupted."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: could not read saved tasks. Starting fresh.")
        return []


def save_tasks(tasks):
    """Save the current list of tasks to the JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"Error saving tasks: {e}")


def add_task(tasks):
    task = input("Enter the task: ").strip()
    if not task:
        print("Task cannot be empty.")
        return
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print("Task added!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for i, item in enumerate(tasks, start=1):
        status = "✓" if item["done"] else " "
        print(f"[{status}] {i}. {item['task']}")


def complete_task(tasks):
    if not tasks:
        print("No tasks to update.")
        return
    view_tasks(tasks)
    try:
        num = int(input("Enter the task number to mark as done: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if 1 <= num <= len(tasks):
        tasks[num - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as done!")
    else:
        print("Invalid number.")


def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.")
        return
    view_tasks(tasks)
    try:
        num = int(input("Enter the task number to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if 1 <= num <= len(tasks):
        removed = tasks.pop(num - 1)
        save_tasks(tasks)
        print("Deleted:", removed["task"])
    else:
        print("Invalid number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n=== Task Manager (Persistent) ===")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Mark a task as done")
        print("4. Delete a task")
        print("5. Exit")
        choice = input("Your choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
