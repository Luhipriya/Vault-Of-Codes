import json
from datetime import datetime, UTC
import os

TASKS_FILE = "tasks.json"


class Task:
    def __init__(self, title, description="", category="General", status="Pending",
                 created_at=None, completed_at=None):

        self.title = title
        self.description = description
        self.category = category
        self.status = status
        self.created_at = created_at or datetime.now(UTC).isoformat()
        self.completed_at = completed_at

    def mark_complete(self):
        self.status = "Completed"
        self.completed_at = datetime.now(UTC).isoformat()

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "status": self.status,
            "created_at": self.created_at,
            "completed_at": self.completed_at,
        }


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return [Task(**task) for task in json.load(file)]


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump([task.to_dict() for task in tasks], file, indent=4)


def add_task():
    print("\n--- Add Task ---")
    title = input("Title: ").strip()
    description = input("Description (optional): ").strip()
    category = input("Category (Work/Personal/Urgent/General): ").capitalize().strip()

    if category not in ["Work", "Personal", "Urgent", "General"]:
        category = "General"

    task = Task(title, description, category)
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)

    print("\nTask added successfully!")
    input("\nPress Enter to continue...")


def view_tasks():
    print("\n--- Your Tasks ---")
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        input("\nPress Enter to continue...")
        return

    for idx, task in enumerate(tasks, start=1):
        print(f"\n[{idx}] {task.title}")
        print(f"   Description : {task.description}")
        print(f"   Category    : {task.category}")
        print(f"   Status      : {task.status}")
        print(f"   Created At  : {task.created_at}")
        if task.completed_at:
            print(f"   Completed At: {task.completed_at}")

    input("\nPress Enter to continue...")


def delete_task():
    tasks = load_tasks()
    view_tasks()

    try:
        task_no = int(input("\nEnter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            tasks.pop(task_no - 1)
            save_tasks(tasks)
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

    input("\nPress Enter to continue...")


def mark_task_complete():
    tasks = load_tasks()
    view_tasks()

    try:
        task_no = int(input("\nEnter task number to mark complete: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1].mark_complete()
            save_tasks(tasks)
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

    input("\nPress Enter to continue...")


def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")

        print("\n==== PERSONAL TO-DO LIST APPLICATION ====")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            mark_task_complete()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
