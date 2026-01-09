"""
Contract tests for the incomplete command functionality.
"""

from src.services.task_service import TaskService


class TestIncompleteCommandContract:
    """Contract tests for incomplete command functionality."""

    def test_incomplete_existing_task_changes_status_to_false(self):
        """Test that marking an existing task as incomplete changes its status to False."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")
        # First, mark as complete
        service.toggle_task_completion(task.id)
        # Verify it's complete
        assert service.get_task_by_id(task.id).completed is True

        # Now mark as incomplete
        result = service.toggle_task_completion(task.id)

        # Verify the operation was successful
        assert result is True

        # Verify the task status is now False
        updated_task = service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is False

    def test_incomplete_nonexistent_task_returns_false(self):
        """Test that marking a nonexistent task as incomplete returns False."""
        service = TaskService()

        result = service.toggle_task_completion(999)

        assert result is False

    def test_incomplete_already_incomplete_task_toggles_to_complete(self):
        """Test that marking an already incomplete task toggles it to complete."""
        service = TaskService()
        task = service.add_task("Test Task")
        # Verify it's initially incomplete
        assert service.get_task_by_id(task.id).completed is False

        # Toggle to complete
        result = service.toggle_task_completion(task.id)

        assert result is True
        assert service.get_task_by_id(task.id).completed is True

    def test_incomplete_command_preserves_other_attributes(self):
        """Test that marking a task as incomplete preserves its other attributes."""
        service = TaskService()
        task = service.add_task("Test Title", "Test Description")
        # First mark as complete
        service.toggle_task_completion(task.id)
        assert service.get_task_by_id(task.id).completed is True

        # Now mark as incomplete
        service.toggle_task_completion(task.id)

        updated_task = service.get_task_by_id(task.id)

        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == task.title
        assert updated_task.description == task.description
        # Only the completed status should have changed
        assert updated_task.completed is False

    def test_incomplete_command_returns_boolean_result(self):
        """Test that the incomplete command returns a boolean result."""
        service = TaskService()
        task = service.add_task("Test Task")
        # First mark as complete
        service.toggle_task_completion(task.id)

        result = service.toggle_task_completion(task.id)

        assert isinstance(result, bool)
        assert result is True

    def test_incomplete_command_with_multiple_tasks(self):
        """Test marking tasks as incomplete among multiple tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Mark all as complete first
        service.toggle_task_completion(task1.id)
        service.toggle_task_completion(task2.id)
        service.toggle_task_completion(task3.id)

        # Then mark task2 as incomplete
        result = service.toggle_task_completion(task2.id)

        assert result is True

        # Verify only task2 is now incomplete
        assert service.get_task_by_id(task1.id).completed is True
        assert service.get_task_by_id(task2.id).completed is False
        assert service.get_task_by_id(task3.id).completed is True