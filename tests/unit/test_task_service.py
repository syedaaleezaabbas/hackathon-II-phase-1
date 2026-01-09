"""
Unit tests for the TaskService
"""
import pytest
from src.models.task import Task
from src.services.task_service import TaskService
from src.lib.errors import TaskNotFoundError, InvalidTaskDataError


class TestTaskService:
    """
    Unit tests for the TaskService class
    """

    def setup_method(self):
        """
        Set up a fresh TaskService instance for each test
        """
        self.service = TaskService()

    def test_add_task_success(self):
        """
        Test adding a task successfully
        """
        task = self.service.add_task("Test Title", "Test Description")

        assert isinstance(task, Task)
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        assert task.id == 1  # First task should have ID 1

    def test_add_task_without_description(self):
        """
        Test adding a task without description
        """
        task = self.service.add_task("Test Title")

        assert isinstance(task, Task)
        assert task.title == "Test Title"
        assert task.description is None  # Should be None based on current implementation
        assert task.completed is False

    def test_add_task_with_empty_title_raises_error(self):
        """
        Test that adding a task with empty title raises InvalidTaskDataError
        """
        with pytest.raises(InvalidTaskDataError, match="Task title cannot be empty"):
            self.service.add_task("")

    def test_get_all_tasks_initially_empty(self):
        """
        Test getting all tasks when none exist
        """
        tasks = self.service.get_all_tasks()

        assert len(tasks) == 0

    def test_get_all_tasks_after_adding(self):
        """
        Test getting all tasks after adding some
        """
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")

        tasks = self.service.get_all_tasks()

        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

    def test_get_task_by_id_found(self):
        """
        Test getting a task by ID when it exists
        """
        added_task = self.service.add_task("Test Task")
        retrieved_task = self.service.get_task_by_id(added_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == "Test Task"

    def test_get_task_by_id_not_found(self):
        """
        Test getting a task by ID when it doesn't exist
        """
        retrieved_task = self.service.get_task_by_id(999)

        assert retrieved_task is None

    def test_update_task_success(self):
        """
        Test updating a task successfully
        """
        task = self.service.add_task("Original Title", "Original Description")

        result = self.service.update_task(task.id, "New Title", "New Description")

        assert result is True

        # Verify the task was updated
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_partial_fields(self):
        """
        Test updating only some fields of a task
        """
        task = self.service.add_task("Original Title", "Original Description")

        # Update only the title
        result = self.service.update_task(task.id, title="New Title")

        assert result is True

        # Verify only the title was updated
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_not_found(self):
        """
        Test updating a task that doesn't exist
        """
        result = self.service.update_task(999, "New Title")

        assert result is False

    def test_update_task_with_empty_title_raises_error(self):
        """
        Test that updating a task with empty title raises InvalidTaskDataError
        """
        task = self.service.add_task("Original Title")

        with pytest.raises(InvalidTaskDataError, match="Task title cannot be empty"):
            self.service.update_task(task.id, title="")

    def test_delete_task_success(self):
        """
        Test deleting a task successfully
        """
        task = self.service.add_task("Test Task")

        result = self.service.delete_task(task.id)

        assert result is True

        # Verify the task no longer exists
        assert self.service.get_task_by_id(task.id) is None

    def test_delete_task_not_found(self):
        """
        Test deleting a task that doesn't exist
        """
        result = self.service.delete_task(999)

        assert result is False

    def test_toggle_task_completion_success(self):
        """
        Test toggling task completion status successfully
        """
        task = self.service.add_task("Test Task")

        # Verify initial state (should be False by default)
        assert task.completed is False

        result = self.service.toggle_task_completion(task.id)

        assert result is True

        # Verify the task was updated
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is True  # Should now be True (was False initially)

    def test_toggle_task_completion_not_found(self):
        """
        Test toggling completion status for a task that doesn't exist
        """
        result = self.service.toggle_task_completion(999)

        assert result is False

    def test_multiple_tasks_with_sequential_ids(self):
        """
        Test that multiple tasks get sequential IDs
        """
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3