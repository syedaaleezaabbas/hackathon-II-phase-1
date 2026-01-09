# Data Model: Todo App Phase 1

## Task Entity

### Fields
- **id**: Integer, required, auto-generated unique identifier
- **title**: String, required, task title
- **description**: String, optional, task details
- **completed**: Boolean, required, completion status (default: False)

### Relationships
- The Task entity is independent and contains all required information within itself

### Validation Rules
- **id**: Must be a positive integer, auto-assigned sequentially
- **title**: Must be a non-empty string (length > 0)
- **description**: Can be empty string or any length string
- **completed**: Must be a boolean value (True/False)

### State Transitions
- **Incomplete to Complete**: When user marks task as complete via menu option 5
- **Complete to Incomplete**: When user marks task as incomplete via menu option 5
- **New Task**: Starts with completed=False by default

## Task Collection

### Structure
- Stored as a Python list containing Task entities (dictionaries)
- Maintains order of insertion
- Indexed by the unique id field for efficient lookup

### Operations
- **Add**: Append new task to the list
- **View**: Iterate through the list to display all tasks
- **Update**: Find by id and modify specific fields
- **Delete**: Remove by id from the list
- **Toggle Completion**: Find by id and flip the completed status