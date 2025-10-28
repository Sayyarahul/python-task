from tabulate import tabulate
from database import setup_database
from models import add_task, list_tasks, complete_task, delete_task

setup_database()

def show_menu():
    print("\n=== 📝 Task Manager CLI ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Delete Task")
    print("5. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)
            print("✅ Task added!")
        elif choice == "2":
            tasks = list_tasks()
            table = [(t[0], t[1], "✅" if t[2] else "❌") for t in tasks]
            print(tabulate(table, headers=["ID", "Title", "Status"]))
        elif choice == "3":
            task_id = input("Enter task ID to complete: ")
            complete_task(task_id)
            print("🎯 Task marked as complete!")
        elif choice == "4":
            task_id = input("Enter task ID to delete: ")
            delete_task(task_id)
            print("🗑️ Task deleted!")
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
