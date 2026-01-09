"""
Contract tests for the add command functionality.
"""

import pytest
from src.services.task_service import TaskService
from src.models.task import Task


class TestAddCommandContract:
    """Contract tests for add command functionality."""

    def test_add_task_with_title_and_description(self):
        """Test adding task with title and description returns correct task object."""
        service = TaskService()

        task = service.add_task("Test Title", "Test Description")

        assert isinstance(task, Task)
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        assert task.id is not None
        assert isinstance(task.id, int)
        assert task.id > 0

    def test_add_task_with_title_only(self):
        """Test adding task with only title returns correct task object."""
        service = TaskService()

        task = service.add_task("Test Title")

        assert isinstance(task, Task)
        assert task.title == "Test Title"
        assert task.description is None
        assert task.completed is False
        assert task.id is not None
        assert isinstance(task.id, int)
        assert task.id > 0

    def test_add_task_assigns_unique_ids(self):
        """Test adding multiple tasks assigns unique IDs."""
        service = TaskService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")

        assert task1.id != task2.id
        assert task1.id == 1
        assert task2.id == 2

    def test_add_task_validation_rejects_empty_title(self):
        """Test adding task with empty title raises InvalidTaskDataError."""
        service = TaskService()

        with pytest.raises(Exception):  # Should be InvalidTaskDataError
            service.add_task("")

    def test_add_task_validation_rejects_whitespace_only_title(self):
        """Test adding task with whitespace-only title raises InvalidTaskDataError."""
        service = TaskService()

        with pytest.raises(Exception):  # Should be InvalidTaskDataError
            service.add_task("   ")

    def test_added_task_is_in_task_list(self):
        """Test that added task is retrievable from the service."""
        service = TaskService()

        added_task = service.add_task("Test Title")

        retrieved_task = service.get_task_by_id(added_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.description == added_task.description
        assert retrieved_task.completed == added_task.completed

    def test_add_task_default_completion_status(self):
        """Test that added task has default completion status of False."""
        service = TaskService()

        task = service.add_task("Test Title")

        assert task.completed is False