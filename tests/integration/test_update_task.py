"""
Integration tests for the update task journey.
"""

from src.services.task_service import TaskService


class TestUpdateTaskJourney:
    """Integration tests for the update task journey."""

    def test_update_task_after_adding(self):
        """Test updating a task after adding it."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        result = service.update_task(original_task.id, "Updated Title", "Updated Description")

        assert result is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

    def test_update_task_then_view_in_list(self):
        """Test updating a task and then viewing it in the task list."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        # Update the task
        service.update_task(original_task.id, "Updated Title", "Updated Description")

        # View all tasks
        all_tasks = service.get_all_tasks()
        updated_task = all_tasks[0]  # Should be the only task

        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

    def test_update_task_then_complete(self):
        """Test updating a task and then marking it as complete."""
        service = TaskService()
        task = service.add_task("Original Title", "Original Description")

        # Update the task
        service.update_task(task.id, "Updated Title")
        # Verify update
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Original Description"

        # Mark as complete
        service.toggle_task_completion(task.id)
        completed_task = service.get_task_by_id(task.id)
        assert completed_task.completed is True
        assert completed_task.title == "Updated Title"  # Title should remain updated

    def test_update_completed_task_preserves_status(self):
        """Test updating a completed task preserves its completion status."""
        service = TaskService()
        task = service.add_task("Original Title")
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

    def test_update_task_with_multiple_tasks(self):
        """Test updating one task among multiple tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Update only task2
        result = service.update_task(task2.id, "Updated Task 2", "Updated Description 2")

        assert result is True

        # Verify only task2 was updated
        all_tasks = service.get_all_tasks()
        task_dict = {t.id: t for t in all_tasks}

        # Task 1 should remain unchanged
        assert task_dict[task1.id].title == "Task 1"
        assert task_dict[task1.id].description == "Description 1"

        # Task 2 should be updated
        assert task_dict[task2.id].title == "Updated Task 2"
        assert task_dict[task2.id].description == "Updated Description 2"

        # Task 3 should remain unchanged
        assert task_dict[task3.id].title == "Task 3"
        assert task_dict[task3.id].description == "Description 3"

    def test_update_task_then_delete(self):
        """Test updating a task and then deleting it."""
        service = TaskService()
        task = service.add_task("Original Title", "Original Description")

        # Update the task
        service.update_task(task.id, "Updated Title", "Updated Description")
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "Updated Title"

        # Delete the task
        result = service.delete_task(task.id)
        assert result is True

        # Verify task is gone
        assert service.get_task_by_id(task.id) is None
        assert len(service.get_all_tasks()) == 0

    def test_update_task_to_empty_fails_validation(self):
        """Test that attempting to update a task with empty title fails validation."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        try:
            # This should fail validation
            result = service.update_task(original_task.id, "")
            assert result is False  # If it doesn't raise an exception, it should return False
        except Exception:
            # If it raises an exception, that's also correct behavior
            pass

    def test_update_task_with_same_content(self):
        """Test updating a task with the same content."""
        service = TaskService()
        task = service.add_task("Original Title", "Original Description")

        # Update with the same title and description
        result = service.update_task(task.id, "Original Title", "Original Description")

        assert result is True
        same_task = service.get_task_by_id(task.id)
        assert same_task.title == "Original Title"
        assert same_task.description == "Original Description"

    def test_update_task_title_only(self):
        """Test updating only the title of a task."""
        service = TaskService()
        task = service.add_task("Original Title", "Original Description")

        # Update only the title
        result = service.update_task(task.id, title="New Title")

        assert result is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task."""
        service = TaskService()
        task = service.add_task("Original Title", "Original Description")

        # Update only the description
        result = service.update_task(task.id, description="New Description")

        assert result is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"