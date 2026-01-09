# Todo App Phase 1

A command-line Todo application that allows a single user to manage tasks stored entirely in memory.

## Features

- Add new tasks with title and optional description
- View all tasks with ID, title, and completion status
- Update existing task title and description
- Delete tasks by ID
- Mark tasks as complete/incomplete
- All data stored in memory (no persistence)

## Requirements

- Python 3.13 or higher

## Installation

No installation required - just run the Python script directly.

## Usage

### Add a Task

```bash
python src/cli/main.py add --title "Task Title" --description "Task Description"
```

### List All Tasks

```bash
python src/cli/main.py list
```

### Update a Task

```bash
python src/cli/main.py update --id 1 --title "New Title" --description "New Description"
```

### Delete a Task

```bash
python src/cli/main.py delete --id 1
```

### Mark Task as Complete

```bash
python src/cli/main.py complete --id 1
```

### Mark Task as Incomplete

```bash
python src/cli/main.py incomplete --id 1
```

## Architecture

The application follows a clean architecture with clear separation of concerns:

- **Models** (`src/models/`): Task and TaskList entities
- **Services** (`src/services/`): Business logic in TaskService
- **CLI** (`src/cli/`): Command-line interface
- **Lib** (`src/lib/`): Utilities and error handling

## Running Tests

To run the tests:

```bash
pip install pytest
pytest tests/
```

## Development

The application was developed using Spec-Driven Development with Claude Code, following the principles outlined in the project constitution.