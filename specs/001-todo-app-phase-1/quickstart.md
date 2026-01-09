# Quickstart Guide: Todo App Phase 1

## Prerequisites

- Python 3.13 or higher
- Basic command-line knowledge

## Setup

1. Clone or create the project structure:
```
src/
├── models/
│   └── task.py
├── services/
│   └── task_service.py
├── cli/
│   └── main.py
└── lib/
    └── utils.py
```

2. Verify Python version:
```
python --version
```

## Running the Application

The application will be launched using:
```
python src/cli/main.py
```

Or, if a script is created:
```
python -m src.cli.main
```

## Available Commands

Once the application is implemented, it will support these commands:

### Add a Task
```
python src/cli/main.py add --title "Task Title" --description "Task Description"
```

### View All Tasks
```
python src/cli/main.py list
```

### Update a Task
```
python src/cli/main.py update --id 1 --title "New Title" --description "New Description"
```

### Delete a Task
```
python src/cli/main.py delete --id 1
```

### Mark Task Complete/Incomplete
```
python src/cli/main.py complete --id 1  # Mark as complete
python src/cli/main.py incomplete --id 1  # Mark as incomplete
```

## Expected Output Format

Tasks will be displayed in a tabular format showing:
- ID
- Title
- Description (truncated if too long)
- Status (Completed/Incomplete)

## Troubleshooting

- If you get "command not found" errors, ensure Python is in your PATH
- If you get import errors, check that you're running from the project root
- If you encounter issues, make sure you're using Python 3.13+

## Development

For development, you can run tests using pytest:
```
pytest tests/
```