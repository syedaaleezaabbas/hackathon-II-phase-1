"""
Task model representing a single todo item.
"""

from typing import Optional


class Task:
    """
    Represents a single todo item with id, title, description, and completion status.
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Required task title
            description (str, optional): Optional task description
            completed (bool): Completion status, defaults to False
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = completed

    def toggle_completion(self) -> None:
        """
        Toggle the completion status of the task.
        """
        self.completed = not self.completed

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """
        Update the task's title and/or description.

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty")
            self.title = title.strip()

        if description is not None:
            self.description = description.strip() if description else None

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    def __repr__(self) -> str:
        """
        String representation of the task.

        Returns:
            str: String representation
        """
        status = "X" if self.completed else "O"
        return f"Task({self.id}) [{status}] {self.title}"