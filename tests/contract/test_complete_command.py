"""
Contract tests for the complete command functionality.
"""

from src.services.task_service import TaskService


class TestCompleteCommandContract:
    """Contract tests for complete command functionality."""

    def test_complete_existing_task_changes_status_to_true(self):
        """Test that completing an existing task changes its status to True."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Initially should be False
        assert task.completed is False

        # Complete the task
        result = service.toggle_task_completion(task.id)

        # Verify the operation was successful
        assert result is True

        # Verify the task status is now True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is True

    def test_complete_nonexistent_task_returns_false(self):
        """Test that completing a nonexistent task returns False."""
        service = TaskService()

        result = service.toggle_task_completion(999)

        assert result is False

    def test_complete_already_completed_task_toggles_to_incomplete(self):
        """Test that completing an already completed task toggles it back to incomplete."""
        service = TaskService()
        task = service.add_task("Test Task")
        # First, mark as complete
        service.toggle_task_completion(task.id)
        # Verify it's complete
        assert service.get_task_by_id(task.id).completed is True

        # Now toggle again (should make it incomplete)
        result = service.toggle_task_completion(task.id)

        assert result is True
        assert service.get_task_by_id(task.id).completed is False

    def test_complete_command_preserves_other_attributes(self):
        """Test that completing a task preserves its other attributes."""
        service = TaskService()
        original_task = service.add_task("Test Title", "Test Description")

        # Verify initial state
        initial_task = service.get_task_by_id(original_task.id)
        initial_completed_status = initial_task.completed
        assert initial_completed_status is False  # Should be False by default

        service.toggle_task_completion(original_task.id)

        updated_task = service.get_task_by_id(original_task.id)

        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.title == original_task.title
        assert updated_task.description == original_task.description
        # Only the completed status should have changed
        assert updated_task.completed != initial_completed_status
        assert updated_task.completed is True  # Should now be True

    def test_complete_command_returns_boolean_result(self):
        """Test that the complete command returns a boolean result."""
        service = TaskService()
        task = service.add_task("Test Task")

        result = service.toggle_task_completion(task.id)

        assert isinstance(result, bool)
        assert result is True

    def test_complete_command_with_multiple_tasks(self):
        """Test completing tasks among multiple tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Only complete task2
        result = service.toggle_task_completion(task2.id)

        assert result is True

        # Verify only task2 is completed
        assert service.get_task_by_id(task1.id).completed is False
        assert service.get_task_by_id(task2.id).completed is True
        assert service.get_task_by_id(task3.id).completed is False