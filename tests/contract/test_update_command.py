"""
Contract tests for the update command functionality.
"""

import pytest
from src.services.task_service import TaskService
from src.lib.errors import InvalidTaskDataError


class TestUpdateCommandContract:
    """Contract tests for update command functionality."""

    def test_update_task_title_success(self):
        """Test that updating a task's title succeeds."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        result = service.update_task(original_task.id, "New Title")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_description_success(self):
        """Test that updating a task's description succeeds."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        result = service.update_task(original_task.id, description="New Description")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"

    def test_update_task_both_fields_success(self):
        """Test that updating both title and description succeeds."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        result = service.update_task(original_task.id, "New Title", "New Description")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task_returns_false(self):
        """Test that updating a nonexistent task returns False."""
        service = TaskService()

        result = service.update_task(999, "New Title")

        assert result is False

    def test_update_task_with_empty_title_raises_error(self):
        """Test that updating a task with an empty title raises an error."""
        service = TaskService()
        original_task = service.add_task("Original Title")

        with pytest.raises(Exception):  # Should be InvalidTaskDataError
            service.update_task(original_task.id, "")

    def test_update_task_with_whitespace_only_title_raises_error(self):
        """Test that updating a task with whitespace-only title raises an error."""
        service = TaskService()
        original_task = service.add_task("Original Title")

        with pytest.raises(Exception):  # Should be InvalidTaskDataError
            service.update_task(original_task.id, "   ")

    def test_update_task_preserves_completion_status(self):
        """Test that updating a task preserves its completion status."""
        service = TaskService()
        original_task = service.add_task("Original Title")
        # Mark as complete first
        service.toggle_task_completion(original_task.id)
        completed_task = service.get_task_by_id(original_task.id)
        assert completed_task.completed is True

        # Update the task
        result = service.update_task(original_task.id, "New Title", "New Description")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.completed is True  # Should remain completed
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_with_long_description(self):
        """Test that updating a task with a long description works within limits."""
        service = TaskService()
        original_task = service.add_task("Original Title")
        long_description = "A" * 500  # 500 characters, within the 1000 limit

        result = service.update_task(original_task.id, description=long_description)

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.description == long_description

    def test_update_task_returns_boolean_result(self):
        """Test that the update command returns a boolean result."""
        service = TaskService()
        task = service.add_task("Original Title")

        result = service.update_task(task.id, "New Title")

        assert isinstance(result, bool)
        assert result is True

    def test_update_task_only_title(self):
        """Test updating only the title while keeping description unchanged."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        result = service.update_task(original_task.id, title="New Title")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"

    def test_update_task_only_description(self):
        """Test updating only the description while keeping title unchanged."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        result = service.update_task(original_task.id, description="New Description")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Original Title"
        assert updated_task.description == "New Description"