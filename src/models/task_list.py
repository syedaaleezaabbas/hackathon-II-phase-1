"""
TaskList manager for handling collections of tasks.
"""

from typing import List, Optional
from .task import Task


class TaskList:
    """
    Manages a collection of Task objects in memory.
    """

    def __init__(self):
        """
        Initialize an empty TaskList with an auto-increment counter.
        """
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the list with a unique ID.

        Args:
            title (str): Required task title
            description (str, optional): Optional task description

        Returns:
            Task: The newly created task
        """
        task = Task(task_id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the list.

        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's title or description.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if task was found and updated, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.update(title, description)
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the list by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            bool: True if task was found and status toggled, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.toggle_completion()
            return True
        return False

    def __len__(self) -> int:
        """
        Get the number of tasks in the list.

        Returns:
            int: Number of tasks
        """
        return len(self._tasks)