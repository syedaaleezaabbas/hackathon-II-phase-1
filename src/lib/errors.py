"""
Custom error classes for the Todo application.
"""


class TodoError(Exception):
    """
    Base exception class for the Todo application.
    """
    pass


class TaskNotFoundError(TodoError):
    """
    Raised when a task with the specified ID is not found.
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskDataError(TodoError):
    """
    Raised when invalid data is provided for a task.
    """
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class DuplicateTaskError(TodoError):
    """
    Raised when attempting to create a duplicate task (if applicable).
    """
    def __init__(self, task_title: str):
        self.task_title = task_title
        super().__init__(f"A task with title '{task_title}' already exists")