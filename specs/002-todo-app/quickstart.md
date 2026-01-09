# Quickstart Guide: Todo App Phase 1

## Prerequisites
- Python 3.13 or higher
- No additional dependencies required

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed and accessible

## Running the Application
```bash
python -m src.cli.todo_app
```

## Expected Output
Upon starting, the application will display:
```
✨ Welcome to Todo In-Memory Python Console App
🌸 Welcome to your personal task manager
========== Todo Application ==========
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
6. Exit
Enter your choice (1–6):
```

## Basic Usage Flow
1. Select option 1 to add a task (provide title and optional description)
2. Select option 2 to view all tasks
3. Select option 3 to update an existing task
4. Select option 4 to delete a task
5. Select option 5 to toggle task completion status
6. Select option 6 to exit the application

## Architecture Overview
- **Models**: Task data structure and validation
- **Services**: Business logic for task operations
- **CLI**: Console interface and user interaction
- **Tests**: Comprehensive test coverage

## Development Commands
- Run tests: `pytest tests/`
- Run application: `python src/cli/todo_app.py`