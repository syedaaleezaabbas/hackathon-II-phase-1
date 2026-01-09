"""
Contract tests for the delete command functionality.
"""

from src.services.task_service import TaskService


class TestDeleteCommandContract:
    """Contract tests for delete command functionality."""

    def test_delete_existing_task_removes_it_from_system(self):
        """Test that deleting an existing task removes it from the system."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        result = service.delete_task(task.id)

        assert result is True
        # Verify the task no longer exists
        assert service.get_task_by_id(task.id) is None

    def test_delete_nonexistent_task_returns_false(self):
        """Test that deleting a nonexistent task returns False."""
        service = TaskService()

        result = service.delete_task(999)

        assert result is False

    def test_delete_task_then_verify_not_in_list(self):
        """Test that after deleting a task, it's not in the task list."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Verify task exists initially
        initial_tasks = service.get_all_tasks()
        assert len(initial_tasks) == 1

        # Delete the task
        result = service.delete_task(task.id)

        assert result is True
        # Verify task list is now empty
        final_tasks = service.get_all_tasks()
        assert len(final_tasks) == 0

    def test_delete_one_task_from_multiple_preserves_others(self):
        """Test that deleting one task from multiple preserves the others."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Delete task2
        result = service.delete_task(task2.id)

        assert result is True

        # Verify task2 is gone but others remain
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 2

        task_ids = [t.id for t in remaining_tasks]
        assert task1.id in task_ids
        assert task2.id not in task_ids  # Should be deleted
        assert task3.id in task_ids

    def test_delete_task_returns_boolean_result(self):
        """Test that the delete command returns a boolean result."""
        service = TaskService()
        task = service.add_task("Test Task")

        result = service.delete_task(task.id)

        assert isinstance(result, bool)
        assert result is True

    def test_delete_task_then_add_new_task_does_not_reuse_id(self):
        """Test that after deleting a task, new tasks don't reuse the deleted ID."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Delete task2 (ID = 2)
        service.delete_task(task2.id)

        # Add a new task - it should get ID 4, not reuse ID 2
        new_task = service.add_task("New Task")

        assert new_task.id == 4  # Next available ID after deletion
        # The ID sequence should continue from where it left off

    def test_delete_completed_task(self):
        """Test that deleting a completed task works correctly."""
        service = TaskService()
        task = service.add_task("Test Task")
        # Mark as complete first
        service.toggle_task_completion(task.id)
        completed_task = service.get_task_by_id(task.id)
        assert completed_task.completed is True

        # Delete the completed task
        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task_by_id(task.id) is None

    def test_delete_task_then_try_to_update_returns_false(self):
        """Test that after deleting a task, update operations on it return False."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Delete the task
        service.delete_task(task.id)

        # Try to update the deleted task
        result = service.update_task(task.id, "New Title")

        assert result is False

    def test_delete_task_then_try_to_complete_returns_false(self):
        """Test that after deleting a task, completion operations on it return False."""
        service = TaskService()
        task = service.add_task("Test Task")

        # Delete the task
        service.delete_task(task.id)

        # Try to mark the deleted task as complete
        result = service.toggle_task_completion(task.id)

        assert result is False

    def test_delete_all_tasks_results_in_empty_list(self):
        """Test that deleting all tasks results in an empty list."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Delete all tasks
        service.delete_task(task1.id)
        service.delete_task(task2.id)
        service.delete_task(task3.id)

        # Verify the list is empty
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 0