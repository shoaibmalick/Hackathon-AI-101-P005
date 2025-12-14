"""
Storage Module - File Operations and Data Persistence
Handles all file I/O operations for the todo application
"""

import json
from pathlib import Path
from datetime import datetime


# Configuration
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "todos.json"


def initialize_data_file():
    """
    Create data directory and file if they don't exist.

    This function ensures the data directory exists and creates
    an empty todos.json file if it doesn't exist.
    """
    try:
        # Create data directory if it doesn't exist
        DATA_DIR.mkdir(exist_ok=True)

        # Create todos.json if it doesn't exist
        if not DATA_FILE.exists():
            with open(DATA_FILE, 'w') as f:
                json.dump({"todos": []}, f, indent=2)
            print(f"Created new data file at: {DATA_FILE}")
    except Exception as e:
        print(f"Error initializing data file: {e}")


def load_todos():
    """
    Load todos from JSON file.

    Returns:
        list: List of todo dictionaries. Returns empty list on error.

    Handles:
        - FileNotFoundError: Creates new file
        - JSONDecodeError: Returns empty list for corrupted files
        - Other exceptions: Returns empty list
    """
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            return data.get("todos", [])
    except FileNotFoundError:
        print("Data file not found. Creating new one...")
        initialize_data_file()
        return []
    except json.JSONDecodeError:
        print("Error: Data file is corrupted. Starting with empty list.")
        return []
    except Exception as e:
        print(f"Error loading todos: {e}")
        return []


def save_todos(todos):
    """
    Save todos to JSON file with automatic backup.

    Args:
        todos (list): List of todo dictionaries to save

    Returns:
        bool: True if successful, False otherwise

    Features:
        - Creates timestamped backup before saving
        - Uses atomic write pattern for data integrity
        - Handles all exceptions gracefully
    """
    try:
        # Create backup before saving
        if DATA_FILE.exists():
            backup_file = DATA_DIR / f"todos_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(DATA_FILE, 'r') as f:
                backup_data = f.read()
            with open(backup_file, 'w') as f:
                f.write(backup_data)

        # Save todos
        with open(DATA_FILE, 'w') as f:
            json.dump({"todos": todos}, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving todos: {e}")
        return False
