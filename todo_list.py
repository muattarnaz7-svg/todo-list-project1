

import json
import os

DATA_FILE = "tasks.json"
my_tasks = []  

def load_tasks():
    """Loads tasks from the JSON file into memory (if it exists)."""
    global my_tasks
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                my_tasks = json.load(f)
            print(f"\nLoaded {len(my_tasks)} task(s) from {DATA_FILE}")
        except (json.JSONDecodeError, IOError):
            print("\nCould not read saved tasks. Starting fresh.")
            my_tasks = []
    else:
        my_tasks = []


def save_tasks():
    """Saves the current task list to a JSON file (moves RAM -> Disk)."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(my_tasks, f, indent=2, ensure_ascii=False)


def add_task(task_name):
    """Adds a new task to the list and saves it to disk."""
    my_tasks.append(task_name)
    save_tasks()
    print(f"\nTask added: '{task_name}'")


def view_tasks():
    """Displays all tasks currently in the list."""
    if not my_tasks:
        print("\nNo tasks yet. Your to-do list is empty!")
        return

    print("\nYOUR TO-DO LIST")
    print("-" * 30)
    for index, task in enumerate(my_tasks, start=1):
        print(f"{index}. {task}")
    print("-" * 30)


def remove_task(task_number):
    """Removes a task by its displayed number (1-based index)."""
    if 1 <= task_number <= len(my_tasks):
        removed = my_tasks.pop(task_number - 1)
        save_tasks()
        print(f"\nRemoved: '{removed}'")
    else:
        print("\nInvalid task number.")


# ---------- VIEW (User Interface) ----------
def show_menu():
    print("\n===== DecodeLabs To-Do List =====")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")


def main():
    print("Welcome to the DecodeLabs To-Do List App!")
    load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            task = input("Enter the task: ").strip()
            if task:
                add_task(task)
            else:
                print("\nTask cannot be empty.")

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            view_tasks()
            if my_tasks:
                try:
                    num = int(input("Enter task number to remove: "))
                    remove_task(num)
                except ValueError:
                    print("\nPlease enter a valid number.")

        elif choice == "4":
            print("\nGoodbye! Keep building.")
            break

        else:
            print("\nInvalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()