import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=2)

def show_tasks(tasks):
    if not tasks:
        print("\n No tasks yet!\n")
        return
    print("\n Your Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else "○"
        print(f"  {i}. [{status}] {task['title']}")
    print()

def add_task(tasks):
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"  Added: {title}")

def complete_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to mark done: ")) - 1
    tasks[num]["done"] = True
    save_tasks(tasks)
    print("  Marked as done!")

def delete_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to delete: ")) - 1
    removed = tasks.pop(num)
    save_tasks(tasks)
    print(f"  Deleted: {removed['title']}")

def main():
    tasks = load_tasks()
    while True:
        print("=== TO-DO APP ===")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task done")
        print("4. Delete task")
        print("5. Quit")
        choice = input("\nChoose: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")

main()
