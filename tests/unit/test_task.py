"""
Unit tests for the Task model.
"""

import pytest
from src.models.task import Task
from src.lib.errors import InvalidTaskDataError


class TestTask:
    """Tests for the Task model."""

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=False)

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_create_task_without_description(self):
        """Test creating a task without description."""
        task = Task(task_id=1, title="Test Task", completed=False)

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description is None
        assert task.completed is False

    def test_create_task_defaults_completed_false(self):
        """Test creating a task defaults completed to False."""
        task = Task(task_id=1, title="Test Task")

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.completed is False

    def test_create_task_empty_title_raises_error(self):
        """Test creating a task with empty title raises an error."""
        with pytest.raises(ValueError):
            Task(task_id=1, title="", completed=False)

    def test_create_task_whitespace_only_title_raises_error(self):
        """Test creating a task with whitespace-only title raises an error."""
        with pytest.raises(ValueError):
            Task(task_id=1, title="   ", completed=False)

    def test_toggle_completion(self):
        """Test toggling task completion status."""
        task = Task(task_id=1, title="Test Task")

        # Initially should be False
        assert task.completed is False

        # Toggle once - should become True
        task.toggle_completion()
        assert task.completed is True

        # Toggle again - should become False
        task.toggle_completion()
        assert task.completed is False

    def test_update_task_title(self):
        """Test updating task title."""
        task = Task(task_id=1, title="Original Title")

        task.update(title="Updated Title")

        assert task.title == "Updated Title"

    def test_update_task_description(self):
        """Test updating task description."""
        task = Task(task_id=1, title="Test Title", description="Original Description")

        task.update(description="Updated Description")

        assert task.description == "Updated Description"

    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        task = Task(task_id=1, title="Original Title", description="Original Description")

        task.update(title="New Title", description="New Description")

        assert task.title == "New Title"
        assert task.description == "New Description"

    def test_update_task_empty_title_raises_error(self):
        """Test updating task with empty title raises an error."""
        task = Task(task_id=1, title="Test Title")

        with pytest.raises(ValueError):
            task.update(title="")

    def test_to_dict_returns_correct_format(self):
        """Test converting task to dictionary."""
        task = Task(task_id=1, title="Test Task", description="Test Description", completed=True)
        expected_dict = {
            'id': 1,
            'title': 'Test Task',
            'description': 'Test Description',
            'completed': True
        }

        result = task.to_dict()

        assert result == expected_dict

    def test_repr_returns_correct_format(self):
        """Test string representation of task."""
        # Test completed task
        completed_task = Task(task_id=1, title="Test Task", completed=True)
        assert "X" in repr(completed_task)
        assert "Test Task" in repr(completed_task)

        # Test incomplete task
        incomplete_task = Task(task_id=1, title="Test Task", completed=False)
        assert "O" in repr(incomplete_task)
        assert "Test Task" in repr(incomplete_task)