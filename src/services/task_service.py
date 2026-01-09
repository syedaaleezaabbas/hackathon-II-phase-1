"""
Task service for handling business logic related to tasks.
"""

from typing import List, Optional
from ..models.task_list import TaskList
from ..models.task import Task
from ..lib.errors import TaskNotFoundError, InvalidTaskDataError


class TaskService:
    """
    Service class for handling business logic related to tasks.
    """

    def __init__(self):
        """
        Initialize the TaskService with a TaskList.
        """
        self.task_list = TaskList()

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the task list.

        Args:
            title (str): Required task title
            description (str, optional): Optional task description

        Returns:
            Task: The newly created task

        Raises:
            InvalidTaskDataError: If the title is empty or invalid
        """
        if not title or not title.strip():
            raise InvalidTaskDataError("Task title cannot be empty")

        # Limit description length to 1000 characters as per spec
        if description and len(description) > 1000:
            raise InvalidTaskDataError("Task description cannot exceed 1000 characters")

        return self.task_list.add_task(title, description)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks from the task list.

        Returns:
            List[Task]: List of all tasks
        """
        return self.task_list.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The task if found, None otherwise
        """
        return self.task_list.get_task_by_id(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's title or description.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if task was found and updated, False otherwise

        Raises:
            InvalidTaskDataError: If the new title is empty
        """
        # Validate new title if provided
        if title is not None and (not title or not title.strip()):
            raise InvalidTaskDataError("Task title cannot be empty")

        # Limit description length to 1000 characters as per spec
        if description is not None and len(description) > 1000:
            raise InvalidTaskDataError("Task description cannot exceed 1000 characters")

        return self.task_list.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if task was found and deleted, False otherwise
        """
        return self.task_list.delete_task(task_id)

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            bool: True if task was found and status toggled, False otherwise
        """
        return self.task_list.toggle_task_completion(task_id)

    def get_next_task_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            int: The next available task ID
        """
        # We need to access the internal counter of the task list
        # Since we can't directly access _next_id, we'll return the current count + 1
        return len(self.task_list) + 1