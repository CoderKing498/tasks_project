# Maintain tasks in-memory as a dictionary list.
from attrs import field


tasks = []

# Create a non-repeteable ID variable for products
next_id = 1
task_id = 1

# ----------------------
# FUNCTION: ADD TASK
# ----------------------
"""Adds a new task to the task list."""
def add_task():
    global next_id # Use a variable for keep the sequence of IDs
    
    # Ask how many tasks you want to add
    try:
        task_counter = int(input("How many tasks would you like to add: "))
    except:
        print("Invalid number.")
        return
    
    # Loop for each task
    for idx in range(task_counter):
        # Get task info from user
        t_title = input("Enter task's title: ")
        t_description = input("Enter a brief description for your task: ")
        t_priority = input("What is the priority of your task (high/medium/low): ")
        t_status = input("What is the status of the task (pending/completed):  ").lower()
        if t_priority == "high":
            print("\nThis is a important task.")
        elif t_priority == "medium":
            print("\nIt's a balanced task.")
        elif t_priority == "low":
            print("\nTask is so very easy.")
        elif t_priority == "unknown":
            print("\nUnknown priority.")
        if t_status == "completed":     # Decide the activity of the task.
            print("\nCompleted Task.")
        elif t_status == "pending":
            print("\nPending Task.")
        elif t_status == "unknown":
            print("\nUnknown status.")
        # Assign unique ID and increment counter
        task_id = next_id
        next_id += 1
    
    
        # Create task as a dictionary
        new_task = {
        "task": task_id,
        "title": t_title,
        "description": t_description,
        "priority": t_priority,
        "status": t_status
            }

        # Add task in tasks list
        tasks.append(new_task)
        print(f"Task ID {task_id} added successfully!")
    
    # Print confirmation message
    print("\033[36m" + "-" * 60 + "\033[0m")
    print(f"Successfully {task_counter} task(s) added.")
    print("\033[36m" + "-" * 60 + "\033[0m")

# -----------------------
# FUNCTION: SHOW TASKS
# -----------------------
"""Displays all tasks in the task list."""
def show_tasks():
    # Check if tasks is empty
    if not tasks:
        print("There are NO tasks to perform")
    else:
        # Loop through all tasks and display them:
        for task in tasks:
            print(f"ID: {task['task']}, Title: {task['title']}, Description: {task['description']}, Priority: {task['priority']}, Status: {task['status']}")



# ---------------------
# FUNCTION: SEARCH TASK
# ---------------------
"""Searches for a task by its ID and displays its details."""
def search_task():
    # Search the task with ID
    try:
        searching = int(input("Enter task's ID: "))
    except ValueError:
        print("Invalid ID")
        return
    
    found = False # Flag to check if task exists
    
    
    
    # Search for task in tasks
    for task in tasks:
            print(f"ID: {task_id['task_id']}, Title:{task['title']}, Description: {task['description']}, Priority: {task['priority']}, Status: {task['status']}")
            found = True
            break
    if not found:
        print("Task not found.")



# ---------------------
# FUNCTION: UPDATE TASK
# ---------------------
"""Updates the details of an existing task based on its ID."""
def update_task():
    # Ask for task ID for update
    try:
        update = int(input("Enter task's ID: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    

    
    for task in tasks:
        # Add which field to update
        if task['task'] == update:
            field= input("What do you want to update (title/description/priority/status):  ").lower()
        # Update title
            if field == 'title':
                task['title'] = input("Enter new title: ") # Usamos '=' para asignar
            elif field == 'description':
                task['description'] = input("Enter new description: ") 
            elif field == 'priority':
                task['priority'] = input("Enter new priority: ") 
            elif field == 'status':
                task['status'] = input("Enter new status: ") 
            else:
                print("Invalid field.")
                return
        
            print("Task updated successfully.")
            return
    # If task not found.
    print("Task not found.")


# ---------------------
# FUNCTION: DELETE TASK
# ---------------------

def delete_task():
    """Deletes a task from the task list based on its ID."""
    # Ask for task ID to delete
    try:
        delete = int(input("Enter task's ID you want to delete: "))
    except:
        print("Invalid number.")
        return
    
    # Loop with index to remove them
    for i, task in enumerate(tasks): 
        if task['task'] == delete:
            tasks.pop(i) # Remove task from list
            print("The task has been eliminated")
            return
    print("The task to be removed was not found.")