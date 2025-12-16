import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"


# ---------------- TASK CLASS ----------------
class Task:
    def __init__(self, id, title, description, priority, due_date=None,
                 completed=False, created_at=None):
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.completed = completed
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return self.__dict__


# ---------------- USER CLASS ----------------
class User:
    def __init__(self, username):
        self.username = username
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def get_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None


# ---------------- TASK MANAGER ----------------
class TaskManager:
    def __init__(self):
        self.users = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                for username, tasks in data.items():
                    user = User(username)
                    for t in tasks:
                        user.add_task(Task(**t))
                    self.users[username] = user

    def save_data(self):
        data = {}
        for username, user in self.users.items():
            data[username] = [task.to_dict() for task in user.tasks]

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def get_user(self, username):
        if username not in self.users:
            self.users[username] = User(username)
        return self.users[username]


# ---------------- CLI FUNCTIONS ----------------
def add_task(user):
    title = input("Title: ")
    desc = input("Description: ")
    priority = input("Priority (low/medium/high): ").lower()
    due_date = input("Due Date (YYYY-MM-DD or blank): ") or None

    task_id = len(user.tasks) + 1
    task = Task(task_id, title, desc, priority, due_date)
    user.add_task(task)
    print("✅ Task added!")


def view_tasks(user):
    if not user.tasks:
        print("No tasks available.")
        return

    for task in user.tasks:
        status = "✔" if task.completed else "❌"
        print(f"""
ID: {task.id}
Title: {task.title}
Description: {task.description}
Priority: {task.priority}
Due Date: {task.due_date}
Completed: {status}
Created At: {task.created_at}
-----------------------------
""")


def edit_task(user):
    task_id = int(input("Task ID to edit: "))
    task = user.get_task(task_id)

    if not task:
        print("❌ Task not found.")
        return

    task.title = input(f"New title ({task.title}): ") or task.title
    task.description = input(f"New description ({task.description}): ") or task.description
    task.priority = input(f"New priority ({task.priority}): ") or task.priority
    task.due_date = input(f"New due date ({task.due_date}): ") or task.due_date

    print("✏️ Task updated!")


def delete_task(user):
    task_id = int(input("Task ID to delete: "))
    user.tasks = [task for task in user.tasks if task.id != task_id]
    print("🗑️ Task deleted!")


def mark_task(user):
    task_id = int(input("Task ID: "))
    task = user.get_task(task_id)

    if task:
        task.completed = not task.completed
        print("✅ Task status updated!")
    else:
        print("❌ Task not found.")


def sort_tasks(user):
    print("1. By priority\n2. By due date\n3. By completion\n4. By creation date")
    choice = input("Choose sort option: ")

    if choice == "1":
        user.tasks.sort(key=lambda x: x.priority)
    elif choice == "2":
        user.tasks.sort(key=lambda x: x.due_date or "")
    elif choice == "3":
        user.tasks.sort(key=lambda x: x.completed)
    elif choice == "4":
        user.tasks.sort(key=lambda x: x.created_at)

    print("🔀 Tasks sorted!")


# ---------------- MAIN MENU ----------------
def main():
    manager = TaskManager()
    username = input("Enter username: ")
    user = manager.get_user(username)

    while True:
        print("""
1. Add Task
2. View Tasks
3. Edit Task
4. Delete Task
5. Mark Complete / Incomplete
6. Sort Tasks
7. Exit
""")
        choice = input("Choose an option: ")

        if choice == "1":
            add_task(user)
        elif choice == "2":
            view_tasks(user)
        elif choice == "3":
            edit_task(user)
        elif choice == "4":
            delete_task(user)
        elif choice == "5":
            mark_task(user)
        elif choice == "6":
            sort_tasks(user)
        elif choice == "7":
            manager.save_data()
            print("💾 Data saved. Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
     main()
