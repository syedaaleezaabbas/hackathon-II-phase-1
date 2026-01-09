"""
Contract tests for the list command functionality.
"""

from src.services.task_service import TaskService


class TestListCommandContract:
    """Contract tests for list command functionality."""

    def test_list_empty_tasks_returns_empty_list(self):
        """Test that listing with no tasks returns an empty list."""
        service = TaskService()

        tasks = service.get_all_tasks()

        assert tasks == []
        assert len(tasks) == 0

    def test_list_single_task_returns_list_with_one_task(self):
        """Test that listing with one task returns a list with that task."""
        service = TaskService()
        expected_task = service.add_task("Test Task", "Test Description")

        tasks = service.get_all_tasks()

        assert len(tasks) == 1
        assert tasks[0].id == expected_task.id
        assert tasks[0].title == expected_task.title
        assert tasks[0].description == expected_task.description
        assert tasks[0].completed == expected_task.completed

    def test_list_multiple_tasks_returns_all_tasks(self):
        """Test that listing with multiple tasks returns all tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3")

        tasks = service.get_all_tasks()

        assert len(tasks) == 3

        # Check that all added tasks are in the returned list
        task_ids = [task.id for task in tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id in task_ids

        # Verify specific properties of each task
        for task in tasks:
            if task.id == task1.id:
                assert task.title == "Task 1"
                assert task.description == "Description 1"
            elif task.id == task2.id:
                assert task.title == "Task 2"
                assert task.description == "Description 2"
            elif task.id == task3.id:
                assert task.title == "Task 3"
                assert task.description is None

    def test_list_returns_copy_not_direct_reference(self):
        """Test that the list returned is a copy, not a direct reference."""
        service = TaskService()
        original_task = service.add_task("Test Task")

        tasks_copy = service.get_all_tasks()

        # Modifying the copy shouldn't affect the internal storage
        if tasks_copy:
            tasks_copy.clear()

        # The original task should still be accessible
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 1
        assert remaining_tasks[0].id == original_task.id

    def test_list_preserves_task_attributes(self):
        """Test that all task attributes are preserved in the list."""
        service = TaskService()
        # Add a completed task
        completed_task = service.add_task("Completed Task")
        service.toggle_task_completion(completed_task.id)  # Mark as complete

        # Add an incomplete task
        incomplete_task = service.add_task("Incomplete Task")

        tasks = service.get_all_tasks()

        # Find the tasks by ID
        found_completed = None
        found_incomplete = None
        for task in tasks:
            if task.id == completed_task.id:
                found_completed = task
            elif task.id == incomplete_task.id:
                found_incomplete = task

        # Verify attributes are preserved
        assert found_completed is not None
        assert found_incomplete is not None
        assert found_completed.completed is True  # Was toggled to completed
        assert found_incomplete.completed is False  # Default state