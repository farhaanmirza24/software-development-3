# Use a global list to store all tasks (data store)
tasks = []

def create_task(task_name):
    """Adds a new task to the list."""
    task_name = task_name.strip()
    if task_name:
        # C - Create: Add the new task to the list
        tasks.append(task_name)
        print(f"Task created: '{task_name}'")
    else:
        print("Task name cannot be empty.")

def read_tasks():
    """Displays all tasks in the list."""
    # R - Read: Display all items in the list
    if not tasks:
        print("Your To-Do list is empty!")
        return

    print("\n--- To-Do List ---")
    for index, task in enumerate(tasks):
        # The index is displayed as the task ID (starting from 1)
        print(f"{index + 1}. {task}")
    print("------------------")

def update_task(task_id, new_name):
    """Updates an existing task's name."""
    try:
        # Convert the user-facing ID (1-based) to the list index (0-based)
        index = int(task_id) - 1
        new_name = new_name.strip()
        
        if 0 <= index < len(tasks):
            if new_name:
                # U - Update: Modify the task at the given index
                old_name = tasks[index]
                tasks[index] = new_name
                print(f"Task {task_id} updated from '{old_name}' to '{new_name}'")
            else:
                print("New task name cannot be empty.")
        else:
            print(f"Error: Task ID {task_id} is invalid.")
    except ValueError:
        print("Error: Invalid input for Task ID.")

def delete_task(task_id):
    """Deletes a task from the list."""
    try:
        # Convert the user-facing ID (1-based) to the list index (0-based)
        index = int(task_id) - 1
        
        if 0 <= index < len(tasks):
            # D - Delete: Remove the task at the given index
            deleted_task = tasks.pop(index)
            print(f"Task deleted: '{deleted_task}'")
        else:
            print(f"Error: Task ID {task_id} is invalid.")
    except ValueError:
        print("Error: Invalid input for Task ID.")

def run_crud_app():
    """Main function to run the console application loop."""
    print("Welcome to the Console To-Do List Application (CRUD)")
    while True:
        print("\nChoose an operation:")
        print("1: Add Task (Create)")
        print("2: View Tasks (Read)")
        print("3: Update Task")
        print("4: Delete Task")
        print("5: Exit")
        
        choice = input("Enter choice (1-5): ")

        if choice == '1':
            task = input("Enter the new task name: ")
            create_task(task)
        elif choice == '2':
            read_tasks()
        elif choice == '3':
            read_tasks()
            task_id = input("Enter the ID of the task to update: ")
            new_name = input("Enter the new task name: ")
            update_task(task_id, new_name)
        elif choice == '4':
            read_tasks()
            task_id = input("Enter the ID of the task to delete: ")
            delete_task(task_id)
        elif choice == '5':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

# Run the application
run_crud_app()