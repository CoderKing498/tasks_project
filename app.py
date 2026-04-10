import functions as fun
import file as f

running = True

while running:
    print("\n Welcome to Task Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Save Tasks to CSV")
    print("6. Load Tasks from CSV")
    print("7. Exit")

    choice = input("Select your choice: ")

    if choice == '1':
        fun.add_task()
    elif choice == '2':
        fun.show_tasks()
    elif choice == '3':
        fun.update_task()
    elif choice == '4':
        fun.delete_task()
    elif choice == '5':
        f.save_csv(fun.tasks, "tasks.csv")
    elif choice == '6':
        fun.tasks = f.load_csv("tasks.csv")
    elif choice == '7':
        running = False
        print("Exiting Task Manager.")
    else:
        print("Invalid choice. Please try again.")