# Data Model: Todo App Phase 1

## Task Entity

### Fields
- **id** (integer): Auto-incremented unique identifier
  - Type: int
  - Constraints: Positive integer, unique across all tasks
  - Auto-generated when task is created

- **title** (string): Required task title
  - Type: str
  - Constraints: Required, non-empty string
  - Min length: 1 character

- **description** (string): Optional task details
  - Type: str or None
  - Constraints: Optional field, can be empty
  - Max length: 1000 characters (reasonable limit)

- **completed** (boolean): Completion status
  - Type: bool
  - Default: False
  - Values: True (completed) or False (incomplete)

### Relationships
- **TaskList**: Collection of Task entities
  - Contains multiple Task objects
  - Maintains order of insertion
  - Provides methods for CRUD operations

### Validation Rules
1. **Title Required**: Every task must have a non-empty title
2. **Unique ID**: Each task must have a unique identifier
3. **ID Auto-generation**: IDs are assigned automatically when creating tasks
4. **Description Length**: Descriptions should be no more than 1000 characters
5. **Boolean Status**: Completed field must be either True or False

### State Transitions
- **Creation**: New task with completed=False (default)
- **Update**: Modify title or description
- **Toggle Completion**: Switch between completed=True and completed=False
- **Deletion**: Remove task from TaskList

## TaskList Entity

### Fields
- **tasks** (list): Collection of Task objects
  - Type: List[Task]
  - Maintains order of task creation

### Operations
1. **Add Task**: Create new task with auto-assigned ID
2. **Get All Tasks**: Retrieve all tasks in the list
3. **Get Task by ID**: Retrieve specific task by its unique ID
4. **Update Task**: Modify existing task's title or description
5. **Delete Task**: Remove task from the list
6. **Toggle Task Completion**: Change completion status of a task

### Constraints
- No persistence beyond application lifetime (in-memory only)
- Single-user access (no concurrency concerns)
- Thread-safe operations (if needed in future phases)