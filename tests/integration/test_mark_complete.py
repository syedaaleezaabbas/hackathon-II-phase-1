"""
Integration tests for the mark task complete journey.
"""

from src.services.task_service import TaskService


class TestMarkCompleteJourney:
    """Integration tests for the mark task complete journey."""

    def test_complete_single_task_from_add_to_complete(self):
        """Test adding a task and then marking it as complete."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Verify initial state
        assert task.completed is False

        # Mark as complete
        result = service.toggle_task_completion(task.id)

        # Verify completion
        assert result is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is True
        assert updated_task.title == "Test Task"
        assert updated_task.description == "Test Description"

    def test_complete_then_incomplete_task_toggles_status(self):
        """Test completing a task then marking it as incomplete."""
        service = TaskService()
        task = service.add_task("Test Task")

        # Initially incomplete
        assert service.get_task_by_id(task.id).completed is False

        # Mark as complete
        service.toggle_task_completion(task.id)
        assert service.get_task_by_id(task.id).completed is True

        # Mark as incomplete
        service.toggle_task_completion(task.id)
        assert service.get_task_by_id(task.id).completed is False

    def test_view_tasks_after_completion(self):
        """Test viewing tasks after marking some as complete."""
        service = TaskService()
        task1 = service.add_task("Incomplete Task")
        task2 = service.add_task("Complete Task")
        task3 = service.add_task("Another Incomplete Task")

        # Mark task2 as complete
        service.toggle_task_completion(task2.id)

        # Get all tasks and verify states
        all_tasks = service.get_all_tasks()

        task_dict = {task.id: task for task in all_tasks}
        assert task_dict[task1.id].completed is False
        assert task_dict[task2.id].completed is True
        assert task_dict[task3.id].completed is False

    def test_complete_multiple_tasks_in_sequence(self):
        """Test completing multiple tasks in sequence."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Mark all as complete
        service.toggle_task_completion(task1.id)
        service.toggle_task_completion(task2.id)
        service.toggle_task_completion(task3.id)

        # Verify all are complete
        all_tasks = service.get_all_tasks()
        for task in all_tasks:
            assert task.completed is True

    def test_complete_nonexistent_task_does_not_affect_others(self):
        """Test that trying to complete a nonexistent task doesn't affect other tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")

        # Try to complete nonexistent task
        result = service.toggle_task_completion(999)
        assert result is False

        # Verify other tasks are unaffected
        all_tasks = service.get_all_tasks()
        for task in all_tasks:
            assert task.completed is False

    def test_complete_task_then_update_preserves_completion_status(self):
        """Test updating a task after marking it as complete preserves completion status."""
        service = TaskService()
        task = service.add_task("Original Title", "Original Description")

        # Mark as complete
        service.toggle_task_completion(task.id)
        assert service.get_task_by_id(task.id).completed is True

        # Update the task
        service.update_task(task.id, "Updated Title", "Updated Description")

        # Verify completion status is preserved
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.completed is True
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

    def test_complete_task_then_delete_does_not_error(self):
        """Test that completing a task and then deleting it works properly."""
        service = TaskService()
        task = service.add_task("Test Task")

        # Mark as complete
        service.toggle_task_completion(task.id)
        completed_task = service.get_task_by_id(task.id)
        assert completed_task.completed is True

        # Delete the task
        result = service.delete_task(task.id)
        assert result is True

        # Verify task is gone
        assert service.get_task_by_id(task.id) is None

        # Verify no tasks remain
        assert len(service.get_all_tasks()) == 0

    def test_completion_status_visible_in_list_view(self):
        """Test that completion status is correctly reflected when viewing all tasks."""
        service = TaskService()

        # Add tasks
        task1 = service.add_task("Task 1")  # Incomplete
        task2 = service.add_task("Task 2")  # Will be complete
        task3 = service.add_task("Task 3")  # Incomplete
        task4 = service.add_task("Task 4")  # Will be complete

        # Mark some as complete
        service.toggle_task_completion(task2.id)
        service.toggle_task_completion(task4.id)

        # Get all tasks
        all_tasks = service.get_all_tasks()

        # Create a mapping for easy lookup
        task_map = {task.id: task for task in all_tasks}

        # Verify statuses
        assert task_map[task1.id].completed is False
        assert task_map[task2.id].completed is True
        assert task_map[task3.id].completed is False
        assert task_map[task4.id].completed is True