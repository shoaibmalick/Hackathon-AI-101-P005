# Todo App - Best Practices & Guidelines

## Project Overview
A simple Python todo application using file system storage (JSON) instead of a database.

---

## 1. Data Storage Format

### Choice: JSON
- **Why JSON?**
  - Human-readable and easy to debug
  - Native support in Python via `json` module
  - Flexible for adding new fields
  - Cross-platform compatible

### Alternatives Considered
- **CSV**: Too simple for nested structures
- **Pickle**: Security risks, not human-readable, version-dependent

---

## 2. Project Structure

```
todo-app/
├── main.py           # Entry point and CLI interface
├── todo.py           # Core todo business logic
├── storage.py        # File operations and data persistence
├── models.py         # Data structures and models
├── utils.py          # Helper functions
└── data/
    └── todos.json    # Data storage file
```

---

## 3. Data Model

### Todo Item Structure
Each todo should contain:
- **id**: Unique identifier (UUID or timestamp-based)
- **title**: Task description (required)
- **status**: Current state (pending/completed)
- **created_at**: Timestamp when created
- **updated_at**: Timestamp when last modified

### Optional Fields
- **priority**: Low, Medium, High
- **due_date**: Deadline for task
- **tags**: Categories or labels
- **notes**: Additional details

### Example JSON Structure
```json
{
  "todos": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Complete Python todo app",
      "status": "pending",
      "created_at": "2025-12-14T10:30:00",
      "updated_at": "2025-12-14T10:30:00",
      "priority": "high",
      "due_date": null,
      "tags": ["coding", "project"]
    }
  ]
}
```

---

## 4. File Operations Best Practices

### Critical Rules
1. **Always use `with` statement** for automatic file closing
2. **Implement atomic writes** to prevent data corruption
   - Write to temporary file first
   - Rename temp file to actual file (atomic operation)
3. **Create backups** before modifying data
4. **Handle file locking** if concurrent access is needed

### Error Handling
Must handle these exceptions:
- `FileNotFoundError`: Create file if doesn't exist
- `JSONDecodeError`: Handle corrupted data gracefully
- `PermissionError`: Inform user of access issues
- `OSError`: General file system errors

### Code Example Pattern
```python
# Good practice
with open(file_path, 'r') as f:
    data = json.load(f)

# Atomic write pattern
import tempfile
temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False)
# write to temp_file
# then rename to actual file
```

---

## 5. Error Handling Strategy

### Input Validation
- Validate all user inputs before processing
- Check for empty strings, invalid dates, etc.
- Provide clear error messages

### Graceful Degradation
- If data file is corrupted, offer to create new one
- Log errors for debugging
- Never crash without user-friendly message

---

## 6. Code Organization Principles

### Separation of Concerns
- **UI Layer**: User interaction (CLI/GUI)
- **Business Logic**: Todo operations
- **Data Layer**: File storage operations

### Modularity
- One function/class = one responsibility
- Easy to test individual components
- Reusable code

### Code Style
- Follow **PEP 8** style guide
- Use meaningful variable names
- Add **docstrings** to all functions/classes
- Type hints for better code clarity

---

## 7. Core Features to Implement

### Essential Features
1. **Add Todo**: Create new task
2. **List Todos**: Display all/pending/completed tasks
3. **Mark Complete**: Toggle task completion status
4. **Delete Todo**: Remove task
5. **Edit Todo**: Modify existing task

### Nice-to-Have Features
- Search/filter by keyword
- Filter by status, priority, tags
- Sort by date, priority
- Statistics (total, completed, pending)
- Export to different formats

---

## 8. Technical Recommendations

### Libraries to Use
- `pathlib`: For cross-platform file path handling
- `json`: For data serialization
- `argparse` or `click`: For command-line interface
- `datetime`: For timestamp handling
- `uuid`: For generating unique IDs

### Development Practices
1. **Use `pathlib.Path`** instead of string paths
2. **Add unit tests** for critical functions
3. **Create `.gitignore`** to exclude data files
4. **Document functions** with docstrings
5. **Version control** with git

### Example .gitignore
```
data/
*.json
__pycache__/
*.pyc
.env
```

---

## 9. Security Considerations

- Don't store sensitive data in todos
- Validate file paths to prevent directory traversal
- Sanitize user input
- Use appropriate file permissions

---

## 10. Future Enhancements (Out of Scope for MVP)

- Multi-user support
- Cloud sync
- Reminders/notifications
- Web interface
- Mobile app
- Database migration path

---

## Development Workflow

1. Start with data model and storage layer
2. Implement core business logic
3. Add CLI interface
4. Write unit tests
5. Add error handling
6. Refine user experience
7. Document usage

---

## Notes for AI Assistants (Claude)

This file serves as context for development:
- Follow these practices when modifying code
- Maintain consistency with established patterns
- Reference this file when making architectural decisions
- Update this file when practices evolve
