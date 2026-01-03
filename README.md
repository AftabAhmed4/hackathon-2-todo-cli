# Interactive Todo CLI Application

An interactive, menu-based command-line application for managing tasks in memory.

## Features

- **Interactive Menu**: User-friendly numbered options for all operations.
- **Add Tasks**: Create tasks with titles and optional descriptions.
- **Update Tasks**: Modify current task details by ID.
- **View Tasks**: Display all tasks with status indicators.
- **Toggle Status**: Easily mark tasks as complete or pending.
- **Delete Tasks**: Remove tasks with a confirmation prompt.

## Prerequisites

- Python 3.12+ (Tested on Python 3.12/3.13)
- Windows Terminal (Safe mode enabled for standard encodings)

## Running the Application

To ensure correct module resolution and terminal compatibility, run the application from the project root:

```bash
# Set PYTHONPATH and run the main entry point
PYTHONPATH=src python src/main.py
```

## Usage Guide

When the application starts, you will see the following menu:

```text
==============================
Todo List Manager
==============================
1. Add Task
2. Update Task
3. View Tasks
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
==============================
Enter choice (1-6):
```

1.  **Add Task**: Enter a title (required) and a description (optional).
2.  **Update Task**: Provide the Task ID, then enter new details (press Enter to keep existing).
3.  **View Tasks**: Lists all tasks. `[DONE]` indicates completed, `[TODO]` indicates pending.
4.  **Delete Task**: Enter the Task ID and confirm with `y`.
5.  **Mark Complete/Incomplete**: Enter the Task ID to toggle its current status.
6.  **Exit**: Gracefully shuts down the application.

## Architecture

The project follows a modular structure for clean separation of concerns:

- `src/models.py`: Data structures (`Task` dataclass, `Status` enum).
- `src/todo.py`: Business logic (`TodoManager` class).
- `src/main.py`: Interactive CLI interface and menu routing.

## Limitations

- **In-Memory Storage**: All tasks are stored in memory and will be lost once the application exits.
- **Single Session**: No persistence across different runs.

## Development

This application was developed using **Spec-Driven Development** principles.

**Code Quality Standards**:
- PEP 8 (naming and formatting)
- PEP 257 (docstrings)
- Full type hinting
- Robust error handling for user inputs
