# API Contracts: Todo App Phase 1

## CLI Command Interface

### Add Task Command
- **Command**: `add`
- **Parameters**:
  - `--title` (required): Task title (string)
  - `--description` (optional): Task description (string)
- **Response**: Success message with assigned task ID
- **Errors**:
  - Missing title returns error message
  - Invalid input returns error message

### List Tasks Command
- **Command**: `list`
- **Parameters**: None
- **Response**: Table of all tasks with ID, title, description, and completion status
- **Errors**: None (empty list is valid)

### Update Task Command
- **Command**: `update`
- **Parameters**:
  - `--id` (required): Task ID (integer)
  - `--title` (optional): New task title (string)
  - `--description` (optional): New task description (string)
- **Response**: Success message confirming update
- **Errors**:
  - Invalid ID returns error message
  - Missing required parameters returns error message

### Delete Task Command
- **Command**: `delete`
- **Parameters**:
  - `--id` (required): Task ID (integer)
- **Response**: Success message confirming deletion
- **Errors**: Invalid ID returns error message

### Complete Task Command
- **Command**: `complete`
- **Parameters**:
  - `--id` (required): Task ID (integer)
- **Response**: Success message confirming completion status update
- **Errors**: Invalid ID returns error message

### Incomplete Task Command
- **Command**: `incomplete`
- **Parameters**:
  - `--id` (required): Task ID (integer)
- **Response**: Success message confirming completion status update
- **Errors**: Invalid ID returns error message

## Data Models

### Task Object
```
{
  "id": integer,
  "title": string,
  "description": string,
  "completed": boolean
}
```

### Response Objects
#### Success Response
```
{
  "success": true,
  "message": string,
  "data": object (optional)
}
```

#### Error Response
```
{
  "success": false,
  "error": string,
  "message": string
}
```

## Error Handling

All commands follow the same error handling pattern:
- Invalid inputs return user-friendly error messages
- Non-existent task IDs return appropriate error messages
- Missing required parameters return error messages
- Application continues running after errors (does not crash)