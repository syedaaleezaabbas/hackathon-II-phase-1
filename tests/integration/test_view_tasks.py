"""
Integration tests for the view tasks journey.
"""

from src.services.task_service import TaskService


class TestViewTasksJourney:
    """Integration tests for the view tasks journey."""

    def test_view_empty_list_shows_no_tasks(self):
        """Test viewing an empty task list."""
        service = TaskService()

        tasks = service.get_all_tasks()

        assert len(tasks) == 0

    def test_view_single_task_after_adding(self):
        """Test viewing a single task after adding it."""
        service = TaskService()
        added_task = service.add_task("Single Task", "Single Description")

        tasks = service.get_all_tasks()

        assert len(tasks) == 1
        assert tasks[0].id == added_task.id
        assert tasks[0].title == "Single Task"
        assert tasks[0].description == "Single Description"
        assert tasks[0].completed is False

    def test_view_multiple_tasks_after_adding(self):
        """Test viewing multiple tasks after adding them."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3", "Description 3")

        tasks = service.get_all_tasks()

        assert len(tasks) == 3

        # Check each task exists with correct properties
        task_dict = {task.id: task for task in tasks}
        assert task1.id in task_dict
        assert task2.id in task_dict
        assert task3.id in task_dict

        assert task_dict[task1.id].title == "Task 1"
        assert task_dict[task1.id].description == "Description 1"
        assert task_dict[task2.id].title == "Task 2"
        assert task_dict[task2.id].description is None
        assert task_dict[task3.id].title == "Task 3"
        assert task_dict[task3.id].description == "Description 3"

    def test_view_tasks_after_modifications(self):
        """Test viewing tasks after various modifications."""
        service = TaskService()
        task1 = service.add_task("Original Task 1", "Original Description 1")
        task2 = service.add_task("Original Task 2")

        # Update one task
        service.update_task(task1.id, "Updated Task 1", "Updated Description 1")

        # Toggle completion status of another
        service.toggle_task_completion(task2.id)

        tasks = service.get_all_tasks()

        assert len(tasks) == 2

        task_dict = {task.id: task for task in tasks}

        # Verify updated task
        assert task_dict[task1.id].title == "Updated Task 1"
        assert task_dict[task1.id].description == "Updated Description 1"
        assert task_dict[task1.id].completed is False

        # Verify task with toggled completion
        assert task_dict[task2.id].title == "Original Task 2"
        assert task_dict[task2.id].description is None
        assert task_dict[task2.id].completed is True

    def test_view_tasks_after_deletion(self):
        """Test viewing tasks after deleting one."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Delete one task
        service.delete_task(task2.id)

        tasks = service.get_all_tasks()

        assert len(tasks) == 2

        task_ids = [task.id for task in tasks]
        assert task1.id in task_ids
        assert task2.id not in task_ids  # Should be deleted
        assert task3.id in task_ids

    def test_view_tasks_preserves_order_of_addition(self):
        """Test that tasks are returned in order of addition."""
        service = TaskService()
        task1 = service.add_task("First Task")
        task2 = service.add_task("Second Task")
        task3 = service.add_task("Third Task")

        tasks = service.get_all_tasks()

        # Check that tasks are returned in the order they were added
        assert tasks[0].id == task1.id
        assert tasks[1].id == task2.id
        assert tasks[2].id == task3.id

    def test_view_tasks_with_mixed_completion_states(self):
        """Test viewing tasks with different completion states."""
        service = TaskService()
        task1 = service.add_task("Incomplete Task 1")  # Default: incomplete
        task2 = service.add_task("Completed Task")     # Will be marked complete
        service.toggle_task_completion(task2.id)
        task3 = service.add_task("Incomplete Task 2")  # Default: incomplete
        task4 = service.add_task("Completed Task 2")   # Will be marked complete
        service.toggle_task_completion(task4.id)

        tasks = service.get_all_tasks()

        # Count completed and incomplete tasks
        completed_count = sum(1 for task in tasks if task.completed)
        incomplete_count = sum(1 for task in tasks if not task.completed)

        assert len(tasks) == 4
        assert completed_count == 2
        assert incomplete_count == 2

        # Verify specific completion states
        task_dict = {task.id: task for task in tasks}
        assert not task_dict[task1.id].completed  # Originally incomplete
        assert task_dict[task2.id].completed      # Marked complete
        assert not task_dict[task3.id].completed  # Originally incomplete
        assert task_dict[task4.id].completed      # Marked complete