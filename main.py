"""
Todo App - Main Application
A simple file-based todo task manager

Entry point and CLI interface for the todo application
"""

from storage import initialize_data_file
from todo import add_todo, list_todos, search_todos, mark_todo, update_todo, delete_todo


def display_menu():
    """Display the main menu."""
    print("\n" + "="*50)
    print("         TODO APP - TASK MANAGER")
    print("="*50)
    print("1. Add new todo")
    print("2. View all todos")
    print("3. Search todos")
    print("4. Mark todo as complete/incomplete")
    print("5. Update/Edit todo")
    print("6. Delete todo")
    print("7. Exit")
    print("="*50)


def main():
    """
    Main function to run the todo app.

    Initializes the data file and provides a CLI menu for:
        - Adding new todos
        - Viewing all todos
        - Searching todos by keyword
        - Marking todos as complete/incomplete
        - Updating existing todos
        - Deleting todos
        - Exiting the application

    Handles:
        - Keyboard interrupts (Ctrl+C)
        - Invalid menu choices
        - General exceptions
    """
    # Initialize data file
    initialize_data_file()

    print("\nWelcome to Todo App!")

    while True:
        display_menu()

        try:
            choice = input("\nEnter your choice (1-7): ").strip()

            if choice == '1':
                add_todo()
            elif choice == '2':
                list_todos()
            elif choice == '3':
                search_todos()
            elif choice == '4':
                mark_todo()
            elif choice == '5':
                update_todo()
            elif choice == '6':
                delete_todo()
            elif choice == '7':
                print("\nThank you for using Todo App. Goodbye!")
                break
            else:
                print("[ERROR] Invalid choice! Please enter a number between 1-7.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
