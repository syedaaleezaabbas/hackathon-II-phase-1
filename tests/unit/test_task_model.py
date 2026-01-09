"""
Unit tests for the Task model
"""
import pytest
from src.models.task import Task


class TestTaskModel:
    """
    Unit tests for the Task model class
    """

    def test_task_creation_with_valid_data(self):
        """
        Test creating a task with valid data
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=False)
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_task_creation_with_empty_title_raises_error(self):
        """
        Test that creating a task with empty title raises ValueError
        """
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(task_id=1, title="")

    def test_task_creation_with_whitespace_only_title_raises_error(self):
        """
        Test that creating a task with whitespace-only title raises ValueError
        """
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(task_id=1, title="   ")

    def test_task_to_dict(self):
        """
        Test converting task to dictionary
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=True)
        task_dict = task.to_dict()

        expected = {
            'id': 1,
            'title': 'Test Task',
            'description': 'Test Description',
            'completed': True
        }

        assert task_dict == expected

    def test_task_update_title(self):
        """
        Test updating task title
        """
        task = Task(task_id=1, title="Original Title")
        task.update(title="Updated Title")

        assert task.title == "Updated Title"

    def test_task_update_description(self):
        """
        Test updating task description
        """
        task = Task(task_id=1, title="Test Task", description="Original Description")
        task.update(description="Updated Description")

        assert task.description == "Updated Description"

    def test_task_update_title_and_description(self):
        """
        Test updating both title and description
        """
        task = Task(task_id=1, title="Original Title", description="Original Description")
        task.update(title="Updated Title", description="Updated Description")

        assert task.title == "Updated Title"
        assert task.description == "Updated Description"

    def test_task_update_with_empty_title_raises_error(self):
        """
        Test that updating task with empty title raises ValueError
        """
        task = Task(task_id=1, title="Original Title")

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task.update(title="")

    def test_task_toggle_completion(self):
        """
        Test toggling task completion status
        """
        task = Task(task_id=1, title="Test Task", completed=False)

        # Toggle from False to True (method returns None, but updates the task)
        initial_status = task.completed
        return_value = task.toggle_completion()
        assert return_value is None  # The method returns None
        assert task.completed is True  # But the task status is updated

        # Toggle from True to False
        return_value = task.toggle_completion()
        assert return_value is None  # The method returns None
        assert task.completed is False  # But the task status is updated