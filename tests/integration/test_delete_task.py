"""
Integration tests for the delete task journey.
"""

from src.services.task_service import TaskService


class TestDeleteTaskJourney:
    """Integration tests for the delete task journey."""

    def test_delete_task_after_adding(self):
        """Test deleting a task after adding it."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Verify task exists
        assert service.get_task_by_id(task.id) is not None
        assert len(service.get_all_tasks()) == 1

        # Delete the task
        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task_by_id(task.id) is None
        assert len(service.get_all_tasks()) == 0

    def test_delete_task_then_add_new_task(self):
        """Test deleting a task and then adding a new one."""
        service = TaskService()
        original_task = service.add_task("Original Task", "Original Description")

        # Delete the original task
        service.delete_task(original_task.id)
        assert len(service.get_all_tasks()) == 0

        # Add a new task
        new_task = service.add_task("New Task", "New Description")

        # Verify only the new task exists
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].title == "New Task"
        assert all_tasks[0].description == "New Description"

    def test_delete_task_from_middle_of_list(self):
        """Test deleting a task from the middle of a list of tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Delete the middle task (task2)
        result = service.delete_task(task2.id)

        assert result is True
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 2

        task_titles = [t.title for t in all_tasks]
        assert "Task 1" in task_titles
        assert "Task 2" not in task_titles  # Should be deleted
        assert "Task 3" in task_titles

    def test_delete_task_then_view_remaining(self):
        """Test deleting a task and then viewing the remaining tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Mark task2 as complete before deleting
        service.toggle_task_completion(task2.id)
        assert service.get_task_by_id(task2.id).completed is True

        # Delete task2
        service.delete_task(task2.id)

        # View remaining tasks
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 2

        # Verify task1 and task3 remain, with correct states
        task_dict = {t.id: t for t in remaining_tasks}
        assert task1.id in task_dict
        assert task3.id in task_dict
        assert task_dict[task1.id].completed is False
        assert task_dict[task3.id].completed is False

    def test_delete_all_tasks_one_by_one(self):
        """Test deleting all tasks one by one."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Delete all tasks one by one
        result1 = service.delete_task(task1.id)
        result2 = service.delete_task(task2.id)
        result3 = service.delete_task(task3.id)

        assert result1 is True
        assert result2 is True
        assert result3 is True

        # Verify no tasks remain
        assert len(service.get_all_tasks()) == 0
        assert service.get_task_by_id(task1.id) is None
        assert service.get_task_by_id(task2.id) is None
        assert service.get_task_by_id(task3.id) is None

    def test_delete_task_then_update_other_tasks_still_works(self):
        """Test that deleting one task doesn't affect updating other tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Delete task2
        service.delete_task(task2.id)

        # Update task1
        result = service.update_task(task1.id, "Updated Task 1", "Updated Description 1")

        assert result is True
        updated_task = service.get_task_by_id(task1.id)
        assert updated_task is not None
        assert updated_task.title == "Updated Task 1"
        assert updated_task.description == "Updated Description 1"

    def test_delete_completed_task(self):
        """Test deleting a task that has been marked as completed."""
        service = TaskService()
        task = service.add_task("Task to Complete and Delete")

        # Mark as complete
        service.toggle_task_completion(task.id)
        assert service.get_task_by_id(task.id).completed is True

        # Delete the completed task
        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task_by_id(task.id) is None

    def test_delete_task_then_try_operations_on_it_fails_safely(self):
        """Test that after deleting a task, operations on it fail safely."""
        service = TaskService()
        task = service.add_task("Task to Delete")

        # Delete the task
        service.delete_task(task.id)

        # Try various operations on the deleted task
        update_result = service.update_task(task.id, "New Title")
        complete_result = service.toggle_task_completion(task.id)
        get_result = service.get_task_by_id(task.id)

        # All operations should handle the missing task gracefully
        assert update_result is False
        assert complete_result is False
        assert get_result is None

    def test_delete_task_does_not_affect_id_generation(self):
        """Test that deleting tasks doesn't affect the ID generation for new tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")  # Gets ID 1
        task2 = service.add_task("Task 2")  # Gets ID 2
        task3 = service.add_task("Task 3")  # Gets ID 3

        # Delete task2 (ID 2)
        service.delete_task(task2.id)

        # Add a new task - it should get ID 4, not reuse ID 2
        new_task = service.add_task("New Task")  # Should get ID 4

        assert new_task.id == 4

    def test_delete_task_journey_with_mixed_completion_states(self):
        """Test deleting tasks with mixed completion states."""
        service = TaskService()
        task1 = service.add_task("Incomplete Task 1")
        task2 = service.add_task("Complete Task 1")
        task3 = service.add_task("Incomplete Task 2")
        task4 = service.add_task("Complete Task 2")

        # Mark some tasks as complete
        service.toggle_task_completion(task2.id)
        service.toggle_task_completion(task4.id)

        # Verify initial states
        assert service.get_task_by_id(task1.id).completed is False
        assert service.get_task_by_id(task2.id).completed is True
        assert service.get_task_by_id(task3.id).completed is False
        assert service.get_task_by_id(task4.id).completed is True

        # Delete one complete and one incomplete task
        service.delete_task(task2.id)  # Complete task
        service.delete_task(task3.id)  # Incomplete task

        # Verify remaining tasks have correct states
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 2

        remaining_ids = [t.id for t in remaining_tasks]
        assert task1.id in remaining_ids
        assert task4.id in remaining_ids

        # Verify their completion states are preserved
        for task in remaining_tasks:
            if task.id == task1.id:
                assert task.completed is False
            elif task.id == task4.id:
                assert task.completed is True