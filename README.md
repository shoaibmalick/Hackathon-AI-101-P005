# Todo App - Task Manager

A simple, elegant command-line todo application built with Python that uses file-based storage (JSON) for managing your daily tasks.

## Description

This todo app helps you organize and track your tasks efficiently through an intuitive command-line interface. It features a clean table-based display with color-coded status indicators, making it easy to see what needs attention at a glance. All your tasks are stored locally in JSON format, ensuring your data is always accessible and human-readable.

## Features

- **Add Tasks** - Create new todos with title, description, and priority
- **View All Tasks** - Display todos in a formatted table with color-coded status
- **Search Tasks** - Quickly find tasks by keyword (searches title and description)
- **Mark Complete** - Toggle tasks between pending (red) and completed (green)
- **Update Tasks** - Edit title, description, or priority of existing tasks
- **Delete Tasks** - Remove tasks with confirmation
- **Interactive Details** - View full details of any task
- **Automatic Backups** - Creates timestamped backups before saving changes
- **Color-Coded Display** - Red for pending tasks, green for completed tasks
- **Bold Headers** - Easy-to-read table headers

## How to Run

```bash
python main.py
```

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses standard library only)

## Project Structure

```
todo-app/
├── main.py           # Entry point and CLI interface
├── todo.py           # Core todo business logic
├── storage.py        # File operations and data persistence
├── README.md         # This file
└── data/
    └── todos.json    # Data storage file (auto-generated)
```

## Usage

Once you run the application, you'll see a menu with the following options:

```
==================================================
         TODO APP - TASK MANAGER
==================================================
1. Add new todo
2. View all todos
3. Search todos
4. Mark todo as complete/incomplete
5. Update/Edit todo
6. Delete todo
7. Exit
==================================================
```

### Adding a Todo

1. Select option `1`
2. Enter the task title (required)
3. Enter a short description (optional)
4. Enter priority level (optional)

### Viewing Todos

Select option `2` to view all tasks in a table format:
- Each row shows: Number, Title, Description, Priority, Status, Created date
- **PENDING** status appears in red
- **COMPLETED** status appears in green
- Enter a todo number to view full details
- Press Enter to return to menu

### Searching Todos

1. Select option `3`
2. Enter a keyword to search
3. System searches both title and description fields
4. Results displayed in same table format
5. View details of any match or press Enter to go back

### Marking Complete

1. Select option `4`
2. Choose a task number to toggle its status
3. Status switches between PENDING and COMPLETED

### Updating a Todo

1. Select option `5`
2. Choose a task number to edit
3. Update title, description, or priority
4. Press Enter to keep current value for any field
5. Changes are saved only if at least one field is modified

### Deleting a Todo

1. Select option `6`
2. Choose a task number to delete
3. Confirm deletion (y/n)
4. Task is permanently removed

## Data Storage

- All todos are stored in `data/todos.json`
- Each save operation creates a timestamped backup in the `data/` folder
- Data format is human-readable JSON
- Safe to version control (add `data/` to `.gitignore`)

## Color Coding

The app uses ANSI color codes for better visual clarity:
- **Red** - Pending tasks (needs attention)
- **Green** - Completed tasks (done)
- **Bold** - Table headers

## Error Handling

The application handles various error scenarios:
- Missing or corrupted data files
- Invalid user inputs
- File permission issues
- Keyboard interrupts (Ctrl+C)

## Development

Built following best practices:
- **Separation of Concerns** - UI, business logic, and data layers are separate
- **Modular Design** - Easy to test and maintain
- **Error Handling** - Graceful degradation with user-friendly messages
- **PEP 8 Compliant** - Follows Python style guidelines
- **Documented** - Comprehensive docstrings for all functions


## Author

Created by Shoaib Malick as part of project
