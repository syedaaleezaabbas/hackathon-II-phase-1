# Task Service API Contract

## TaskService Interface

### Methods

#### add_task(title: str, description: str = "") -> dict
- **Input**: title (required string), description (optional string)
- **Output**: Task object with id, title, description, and completed fields
- **Behavior**: Creates a new task with auto-generated ID and sets completed to False
- **Errors**: Raises ValueError if title is empty

#### get_all_tasks() -> list
- **Input**: None
- **Output**: List of all task objects
- **Behavior**: Returns all tasks in the collection

#### get_task(task_id: int) -> dict
- **Input**: task_id (integer)
- **Output**: Task object or raises exception if not found
- **Behavior**: Finds and returns a specific task by ID
- **Errors**: Raises KeyError if task_id doesn't exist

#### update_task(task_id: int, title: str = None, description: str = None) -> dict
- **Input**: task_id (required), title (optional), description (optional)
- **Output**: Updated task object
- **Behavior**: Updates specified fields of a task
- **Errors**: Raises KeyError if task_id doesn't exist

#### delete_task(task_id: int) -> bool
- **Input**: task_id (integer)
- **Output**: True if successful, False if task doesn't exist
- **Behavior**: Removes task from collection
- **Errors**: Raises KeyError if task_id doesn't exist

#### toggle_task_completion(task_id: int) -> dict
- **Input**: task_id (integer)
- **Output**: Updated task object with flipped completion status
- **Behavior**: Switches completed status from True to False or vice versa
- **Errors**: Raises KeyError if task_id doesn't exist