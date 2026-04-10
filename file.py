import csv
import os


#--------------------
# FUNCTION: SAVE CSV
# --------------------
def save_csv(tasks, path):
    # Check if inventory is empty
    if not tasks:
        print("Empty tasks, cannot save")
        return
    # Save tasks to CSV file
    try:
        with open(path,"w", newline="") as csvfile:
            fieldnames = ['task', 'title', 'description', 'priority', 'status']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader() 
            # Write each task as a row in the CSV file
            for task in tasks:
                writer.writerow(task)
                print("Tasks saved successfully.")
    except Exception as e:
        print("Error saving file:", e)

# --------------------
# FUNCTION: LOAD CSV
# --------------------
def load_csv(path):
    # Check if file exists
    if not os.path.exists(path):
        print("File does not exist.")
        return []
    
    # Load tasks from CSV file
    try:
        with open(path, "r", newline="") as csvfile:
            reader = csv.DictReader(csvfile)
            tasks = []
            for row in reader:
                task = {
                    "task": int(row['task']),
                    "title": row['title'],
                    "description": row['description'],
                    "priority": row['priority'],
                    "status": row['status']
                }
                tasks.append(task)
            print(f"Loaded {len(tasks)} tasks from file.")
            return tasks
    except Exception as e:
        print("Error loading file:", e)
        return []