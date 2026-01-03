"""
Interactive Todo CLI Application Entry Point.
"""
import sys
from todo import TodoManager
from models import Status

def display_menu():
    """Display the main menu."""
    print("\n" + "="*30)
    print("Todo List Manager")
    print("="*30)
    print("1. Add Task")
    print("2. Update Task")
    print("3. View Tasks")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print("="*30)

def get_user_choice() -> int:
    """Get and validate user menu selection."""
    while True:
        try:
            choice = input("Enter choice (1-6): ")
            choice_int = int(choice)
            if 1 <= choice_int <= 6:
                return choice_int
            print("Invalid choice. Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input. Please enter a valid number (1-6).")

def add_task_handler(manager: TodoManager):
    """Handle adding a task."""
    title = input("Enter task title: ")
    description = input("Enter description (press Enter to skip): ")
    try:
        task = manager.add_task(title, description)
        print(f"[OK] Task #{task.id} added!")
    except ValueError as e:
        print(f"[ERROR] {e}")

def view_tasks_handler(manager: TodoManager):
    """Handle viewing all tasks."""
    tasks = manager.get_all_tasks()
    if not tasks:
        print("No tasks found!")
        return

    print(f"\nTotal Tasks: {len(tasks)}")
    print("-" * 30)
    for task in tasks:
        icon = "[DONE]" if task.status == Status.COMPLETED else "[TODO]"
        print(f"Task #{task.id}: {icon} {task.title}")
        if task.description:
            print(f"   Description: {task.description}")
        print("-" * 30)

def update_task_handler(manager: TodoManager):
    """Handle updating a task."""
    try:
        task_id = int(input("Enter task ID to update: "))
        title = input("Enter new title (press Enter to keep current): ")
        description = input("Enter new description (press Enter to keep current): ")

        # Pass None if the user just pressed Enter
        title_val = title if title.strip() else None
        desc_val = description if description.strip() or description == "" else None

        task = manager.update_task(task_id, title_val, desc_val)
        print(f"[OK] Task #{task.id} updated!")
    except ValueError as e:
        print(f"[ERROR] {e}")

def delete_task_handler(manager: TodoManager):
    """Handle deleting a task."""
    try:
        task_id = int(input("Enter task ID to delete: "))
        # Simple existence check for confirmation display
        manager._find_task(task_id)

        confirm = input(f"Confirm delete Task #{task_id}? (y/n): ")
        if confirm.lower() == 'y':
            manager.delete_task(task_id)
            print(f"[OK] Task #{task_id} deleted!")
        else:
            print("[CANCEL] Deletion cancelled")
    except ValueError as e:
        print(f"[ERROR] {e}")

def toggle_status_handler(manager: TodoManager):
    """Handle toggling task status."""
    try:
        task_id = int(input("Enter task ID to mark: "))
        task = manager.toggle_status(task_id)
        if task.status == Status.COMPLETED:
            print(f"[OK] Task #{task.id} marked as completed!")
        else:
            print(f"[OK] Task #{task.id} marked as pending!")
    except ValueError as e:
        print(f"[ERROR] {e}")

def exit_app():
    """Gracefully exit the application."""
    print("Goodbye! Thanks for using Todo List Manager.")
    sys.exit(0)

def main_loop(manager: TodoManager):
    """Main application loop."""
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            add_task_handler(manager)
        elif choice == 2:
            update_task_handler(manager)
        elif choice == 3:
            view_tasks_handler(manager)
        elif choice == 4:
            delete_task_handler(manager)
        elif choice == 5:
            toggle_status_handler(manager)
        elif choice == 6:
            exit_app()

        input("\nPress Enter to continue...")

def main():
    """Initialize and start the application."""
    print("Welcome to Todo List Manager!")
    manager = TodoManager()
    main_loop(manager)

if __name__ == "__main__":
    main()
