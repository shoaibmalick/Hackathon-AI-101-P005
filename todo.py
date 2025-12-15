"""
Todo Module - Core Business Logic
Contains all todo operations and business logic
"""

from datetime import datetime
import uuid
from storage import load_todos, save_todos


# ANSI Color Codes for terminal output
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def add_todo():
    """
    Add a new todo task.

    Prompts user for:
        - Title (required)
        - Short description
        - Priority

    Creates a new todo with:
        - Unique UUID
        - Status set to 'pending'
        - Created and updated timestamps
    """
    print("\n--- Add New Todo ---")
    title = input("Enter task title: ").strip()
    shortdescription = input("Enter Short description: ").strip()
    priority = input("Enter priority: ").strip()

    if not title:
        print("Error: Task title cannot be empty!")
        return

    # Create new todo
    new_todo = {
        "id": str(uuid.uuid4()),
        "title": title,
        "shortdescription": shortdescription,
        "priority": priority,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    # Load existing todos
    todos = load_todos()

    # Add new todo
    todos.append(new_todo)

    # Save to file
    if save_todos(todos):
        print(f"[SUCCESS] Todo added successfully! (ID: {new_todo['id'][:8]}...)")
    else:
        print("[ERROR] Failed to save todo.")


def list_todos():
    """
    View/List all todo tasks in table format.

    Features:
        - Displays todos in formatted table
        - Shows truncated text for long fields
        - Interactive detail view for full information
        - Allows users to drill down into specific todos
    """
    print("\n--- Todo List ---")
    todos = load_todos()

    if not todos:
        print("No todos found. Your list is empty!")
        return

    # Display total tasks count
    print(f"\nTotal tasks: {len(todos)}")

    # Table header
    print("\n" + "=" * 150)
    print(f"{Colors.BOLD}{'No.':<5} {'Title':<30} {'Description':<35} {'Priority':<10} {'Status':<12} {'Created':<18}{Colors.RESET}")
    print("=" * 150)

    # Table rows
    for idx, todo in enumerate(todos, 1):
        title = todo['title'][:28] + '..' if len(todo['title']) > 30 else todo['title']
        description = todo.get('shortdescription', 'N/A')[:33] + '..' if len(todo.get('shortdescription', '')) > 35 else todo.get('shortdescription', 'N/A')
        priority = todo.get('priority', 'N/A').upper()
        status = todo['status'].upper()
        created = datetime.fromisoformat(todo['created_at']).strftime("%Y-%m-%d %H:%M")

        # Apply color to status based on value
        if status == 'COMPLETED':
            colored_status = f"{Colors.GREEN}{status:<12}{Colors.RESET}"
        else:  # PENDING
            colored_status = f"{Colors.RED}{status:<12}{Colors.RESET}"

        print(f"{idx:<5} {title:<30} {description:<35} {priority:<10} {colored_status} {created:<18}")

    print("=" * 150)

    # Interactive detail view
    while True:
        try:
            choice = input("\nEnter todo number to view full details (or press Enter to go back): ").strip()

            if not choice:
                break

            todo_num = int(choice)

            if 1 <= todo_num <= len(todos):
                todo = todos[todo_num - 1]
                status_text = todo['status'].upper()

                # Apply color to status
                if status_text == 'COMPLETED':
                    colored_status = f"{Colors.GREEN}{status_text}{Colors.RESET}"
                else:
                    colored_status = f"{Colors.RED}{status_text}{Colors.RESET}"

                print("\n" + "=" * 80)
                print("FULL TODO DETAILS")
                print("=" * 80)
                print(f"ID:                  {todo['id']}")
                print(f"Title:               {todo['title']}")
                print(f"Description:         {todo.get('shortdescription', 'N/A')}")
                print(f"Priority:            {todo.get('priority', 'N/A').upper()}")
                print(f"Status:              {colored_status}")
                print(f"Created:             {datetime.fromisoformat(todo['created_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"Last Updated:        {datetime.fromisoformat(todo['updated_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                print("=" * 80)
            else:
                print(f"[ERROR] Invalid todo number! Please enter a number between 1 and {len(todos)}.")
        except ValueError:
            print("[ERROR] Please enter a valid number!")
        except Exception as e:
            print(f"[ERROR] {e}")


def search_todos():
    """
    Search for todos by keyword or number.

    Features:
        - Search by todo number (e.g., "1", "2", "3")
        - Search by keyword in title and description fields
        - Case-insensitive search
        - Displays results in table format
        - Interactive detail view for matches
        - Shows count of matching todos
    """
    print("\n--- Search Todos ---")
    todos = load_todos()

    if not todos:
        print("No todos found. Your list is empty!")
        return

    # Get search keyword or number
    keyword = input("Enter search keyword or todo number: ").strip()

    if not keyword:
        print("[ERROR] Search keyword cannot be empty!")
        return

    # Check if input is a number (search by todo number)
    if keyword.isdigit():
        todo_num = int(keyword)

        if 1 <= todo_num <= len(todos):
            # Show the specific todo directly
            todo = todos[todo_num - 1]
            status_text = todo['status'].upper()

            # Apply color to status
            if status_text == 'COMPLETED':
                colored_status = f"{Colors.GREEN}{status_text}{Colors.RESET}"
            else:
                colored_status = f"{Colors.RED}{status_text}{Colors.RESET}"

            print(f"\n--- Todo #{todo_num} ---")
            print("\n" + "=" * 80)
            print("FULL TODO DETAILS")
            print("=" * 80)
            print(f"ID:                  {todo['id']}")
            print(f"Title:               {todo['title']}")
            print(f"Description:         {todo.get('shortdescription', 'N/A')}")
            print(f"Priority:            {todo.get('priority', 'N/A').upper()}")
            print(f"Status:              {colored_status}")
            print(f"Created:             {datetime.fromisoformat(todo['created_at']).strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Last Updated:        {datetime.fromisoformat(todo['updated_at']).strftime('%Y-%m-%d %H:%M:%S')}")
            print("=" * 80)
            return
        else:
            print(f"[ERROR] Invalid todo number! Please enter a number between 1 and {len(todos)}.")
            return

    # Search for matching todos by keyword (case-insensitive)
    keyword_lower = keyword.lower()
    matching_todos = []

    for todo in todos:
        title = todo.get('title', '').lower()
        description = todo.get('shortdescription', '').lower()

        if keyword_lower in title or keyword_lower in description:
            matching_todos.append(todo)

    # Display results
    if not matching_todos:
        print(f"\nNo todos found matching '{keyword}'")
        return

    print(f"\nFound {len(matching_todos)} todo(s) matching '{keyword}':")

    # Table header
    print("\n" + "=" * 150)
    print(f"{Colors.BOLD}{'No.':<5} {'Title':<30} {'Description':<35} {'Priority':<10} {'Status':<12} {'Created':<18}{Colors.RESET}")
    print("=" * 150)

    # Table rows
    for idx, todo in enumerate(matching_todos, 1):
        title = todo['title'][:28] + '..' if len(todo['title']) > 30 else todo['title']
        description = todo.get('shortdescription', 'N/A')[:33] + '..' if len(todo.get('shortdescription', '')) > 35 else todo.get('shortdescription', 'N/A')
        priority = todo.get('priority', 'N/A').upper()
        status = todo['status'].upper()
        created = datetime.fromisoformat(todo['created_at']).strftime("%Y-%m-%d %H:%M")

        # Apply color to status based on value
        if status == 'COMPLETED':
            colored_status = f"{Colors.GREEN}{status:<12}{Colors.RESET}"
        else:  # PENDING
            colored_status = f"{Colors.RED}{status:<12}{Colors.RESET}"

        print(f"{idx:<5} {title:<30} {description:<35} {priority:<10} {colored_status} {created:<18}")

    print("=" * 150)

    # Interactive detail view
    while True:
        try:
            choice = input("\nEnter todo number to view full details (or press Enter to go back): ").strip()

            if not choice:
                break

            todo_num = int(choice)

            if 1 <= todo_num <= len(matching_todos):
                todo = matching_todos[todo_num - 1]
                status_text = todo['status'].upper()

                # Apply color to status
                if status_text == 'COMPLETED':
                    colored_status = f"{Colors.GREEN}{status_text}{Colors.RESET}"
                else:
                    colored_status = f"{Colors.RED}{status_text}{Colors.RESET}"

                print("\n" + "=" * 80)
                print("FULL TODO DETAILS")
                print("=" * 80)
                print(f"ID:                  {todo['id']}")
                print(f"Title:               {todo['title']}")
                print(f"Description:         {todo.get('shortdescription', 'N/A')}")
                print(f"Priority:            {todo.get('priority', 'N/A').upper()}")
                print(f"Status:              {colored_status}")
                print(f"Created:             {datetime.fromisoformat(todo['created_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"Last Updated:        {datetime.fromisoformat(todo['updated_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                print("=" * 80)
            else:
                print(f"[ERROR] Invalid todo number! Please enter a number between 1 and {len(matching_todos)}.")
        except ValueError:
            print("[ERROR] Please enter a valid number!")
        except Exception as e:
            print(f"[ERROR] {e}")


def mark_todo():
    """
    Mark a task as complete or incomplete.

    Features:
        - Toggles status between 'pending' and 'completed'
        - Updates the 'updated_at' timestamp
        - Shows current status before toggling
    """
    print("\n--- Mark Todo Status ---")
    todos = load_todos()

    if not todos:
        print("No todos found!")
        return

    # Display todos with numbers
    for idx, todo in enumerate(todos, 1):
        status_symbol = "X" if todo["status"] == "completed" else " "
        print(f"{idx}. [{status_symbol}] {todo['title']} ({todo['status']})")

    try:
        choice = int(input("\nEnter task number to toggle status: "))

        if 1 <= choice <= len(todos):
            todo = todos[choice - 1]

            # Toggle status
            if todo["status"] == "pending":
                todo["status"] = "completed"
                print(f"[SUCCESS] Task marked as COMPLETED!")
            else:
                todo["status"] = "pending"
                print(f"[SUCCESS] Task marked as PENDING!")

            # Update timestamp
            todo["updated_at"] = datetime.now().isoformat()

            # Save changes
            save_todos(todos)
        else:
            print("Error: Invalid task number!")
    except ValueError:
        print("Error: Please enter a valid number!")
    except Exception as e:
        print(f"Error: {e}")


def update_todo():
    """
    Update/Edit an existing task.

    Features:
        - Allows selective editing of title, description, or priority
        - Shows current values before editing
        - Press Enter to keep current value
        - Only saves if changes were made
        - Displays summary of updated values
    """
    print("\n--- Update Todo ---")
    todos = load_todos()

    if not todos:
        print("No todos found!")
        return

    # Display todos with numbers
    for idx, todo in enumerate(todos, 1):
        status_symbol = "X" if todo["status"] == "completed" else " "
        print(f"{idx}. [{status_symbol}] {todo['title']}")

    try:
        choice = int(input("\nEnter task number to update: "))

        if 1 <= choice <= len(todos):
            todo = todos[choice - 1]

            # Display current values
            print("\n" + "=" * 60)
            print("CURRENT TODO VALUES:")
            print("=" * 60)
            print(f"Title:               {todo['title']}")
            print(f"Description:         {todo.get('shortdescription', 'N/A')}")
            print(f"Priority:            {todo.get('priority', 'N/A')}")
            print("=" * 60)

            print("\nPress Enter to keep current value for any field.")

            # Edit title
            new_title = input(f"\nNew title (current: {todo['title']}): ").strip()

            # Edit description
            current_desc = todo.get('shortdescription', '')
            new_description = input(f"New description (current: {current_desc}): ").strip()

            # Edit priority
            current_priority = todo.get('priority', '')
            new_priority = input(f"New priority (current: {current_priority}): ").strip()

            # Track if any changes were made
            changes_made = False

            # Apply changes
            if new_title:
                todo["title"] = new_title
                changes_made = True

            if new_description:
                todo["shortdescription"] = new_description
                changes_made = True

            if new_priority:
                todo["priority"] = new_priority
                changes_made = True

            # Save if changes were made
            if changes_made:
                todo["updated_at"] = datetime.now().isoformat()

                if save_todos(todos):
                    print("\n[SUCCESS] Task updated successfully!")
                    print("\nUpdated values:")
                    print(f"  Title: {todo['title']}")
                    print(f"  Description: {todo.get('shortdescription', 'N/A')}")
                    print(f"  Priority: {todo.get('priority', 'N/A')}")
                else:
                    print("[ERROR] Failed to update task.")
            else:
                print("\n[INFO] No changes made. Update cancelled.")
        else:
            print("Error: Invalid task number!")
    except ValueError:
        print("Error: Please enter a valid number!")
    except Exception as e:
        print(f"Error: {e}")


def delete_todo():
    """
    Delete a task.

    Features:
        - Shows all todos with their status
        - Requires confirmation before deletion
        - Permanently removes the todo from storage
    """
    print("\n--- Delete Todo ---")
    todos = load_todos()

    if not todos:
        print("No todos found!")
        return

    # Display todos with numbers
    for idx, todo in enumerate(todos, 1):
        status_symbol = "X" if todo["status"] == "completed" else " "
        print(f"{idx}. [{status_symbol}] {todo['title']}")

    try:
        choice = int(input("\nEnter task number to delete: "))

        if 1 <= choice <= len(todos):
            todo = todos[choice - 1]
            confirm = input(f"Are you sure you want to delete '{todo['title']}'? (y/n): ").lower()

            if confirm == 'y':
                todos.pop(choice - 1)

                if save_todos(todos):
                    print("[SUCCESS] Task deleted successfully!")
                else:
                    print("[ERROR] Failed to delete task.")
            else:
                print("Deletion cancelled.")
        else:
            print("Error: Invalid task number!")
    except ValueError:
        print("Error: Please enter a valid number!")
    except Exception as e:
        print(f"Error: {e}")
