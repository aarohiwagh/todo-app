import sqlite3
from datetime import datetime

#  DATABASE SETUP
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    priority TEXT NOT NULL,
    deadline TEXT,
    completed INTEGER DEFAULT 0
)
""")
conn.commit()


#  TASK MANAGER CLASS 
class TaskManager:

    def add_task(self, title, priority, deadline):
        cursor.execute(
            "INSERT INTO tasks (title, priority, deadline, completed) VALUES (?, ?, ?, 0)",
            (title, priority, deadline),
        )
        conn.commit()
        print("✔ Task added successfully!")

    def view_tasks(self):
        cursor.execute("SELECT * FROM tasks ORDER BY priority DESC")
        rows = cursor.fetchall()

        if not rows:
            print("No tasks available.")
            return

        print("\n------- ALL TASKS -------")
        for row in rows:
            status = "✔ Completed" if row[4] else "⏳ Pending"
            print(
                f"ID: {row[0]} | {row[1]} | Priority: {row[2]} | "
                f"Deadline: {row[3]} | Status: {status}"
            )
        print("-------------------------\n")

    def mark_completed(self, task_id):
        cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        conn.commit()
        print("✔ Task marked as completed!")

    def delete_task(self, task_id):
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        print("🗑 Task deleted successfully!")

    def edit_task(self, task_id, new_title):
        cursor.execute(
            "UPDATE tasks SET title = ? WHERE id = ?",
            (new_title, task_id)
        )
        conn.commit()
        print("✏ Updated successfully!")

    def filter_tasks(self, status):
        if status == "completed":
            cursor.execute("SELECT * FROM tasks WHERE completed = 1")
        else:
            cursor.execute("SELECT * FROM tasks WHERE completed = 0")

        rows = cursor.fetchall()

        if not rows:
            print("No tasks found.")
            return

        print("\n------ FILTERED TASKS ------")
        for row in rows:
            status = "✔ Completed" if row[4] else "⏳ Pending"
            print(
                f"ID: {row[0]} | {row[1]} | Priority: {row[2]} | "
                f"Deadline: {row[3]} | Status: {status}"
            )
        print("-----------------------------\n")


#  MENU SYSTEM 
def main():
    manager = TaskManager()

    while True:
        print("\n====== PRO TO-DO MANAGER ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Edit Task")
        print("6. Filter (Completed / Pending)")
        print("7. Exit")
        print("================================")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            priority = input("Priority (Low / Medium / High): ").capitalize()
            deadline = input("Deadline (DD-MM-YYYY): ")
            manager.add_task(title, priority, deadline)

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            task_id = int(input("Task ID to mark completed: "))
            manager.mark_completed(task_id)

        elif choice == "4":
            task_id = int(input("Task ID to delete: "))
            manager.delete_task(task_id)

        elif choice == "5":
            task_id = int(input("Task ID to edit: "))
            new_title = input("Enter new task name: ")
            manager.edit_task(task_id, new_title)

        elif choice == "6":
            status = input("Type (completed / pending): ").lower()
            manager.filter_tasks(status)

        elif choice == "7":
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice, try again.")


if __name__ == "__main__":
    main()
