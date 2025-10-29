# Simple To-Do List Manager

tasks = []  # store tasks in a list

while True:
    print("\n--- To-Do List Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append({"task": task, "done": False})
        print(f"Task '{task}' added!")

    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, start=1):
                status = "Done" if t["done"] else "Not Done"
                print(f"{i}. {t['task']} [{status}]")

    elif choice == "3":
        if not tasks:
            print("No tasks to complete.")
        else:
            try:
                task_num = int(input("Enter task number to mark complete: "))
                if 1 <= task_num <= len(tasks):
                    tasks[task_num - 1]["done"] = True
                    print(f"Task {task_num} marked as complete!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        print("Exiting To-Do List Manager. Goodbye!")
        break

    else:
        print("Invalid choice. Please select 1-4.")
