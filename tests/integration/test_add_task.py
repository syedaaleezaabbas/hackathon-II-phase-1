"""
Integration tests for the add task journey.
"""

from src.services.task_service import TaskService


class TestAddTaskJourney:
    """Integration tests for the add task journey."""

    def test_add_single_task_and_verify_in_list(self):
        """Test adding a single task and verifying it appears in the task list."""
        service = TaskService()

        task = service.add_task("Buy groceries", "Need to buy milk and bread")

        # Verify task was added
        assert task.title == "Buy groceries"
        assert task.description == "Need to buy milk and bread"
        assert task.completed is False

        # Verify task appears in the list of all tasks
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == task.id
        assert all_tasks[0].title == "Buy groceries"
        assert all_tasks[0].description == "Need to buy milk and bread"

    def test_add_multiple_tasks_and_verify_all_in_list(self):
        """Test adding multiple tasks and verifying all appear in the task list."""
        service = TaskService()

        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3")

        # Verify all tasks were added with correct properties
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 3

        # Check each task individually
        assert all_tasks[0].title == "Task 1"
        assert all_tasks[0].description == "Description 1"
        assert all_tasks[1].title == "Task 2"
        assert all_tasks[1].description == "Description 2"
        assert all_tasks[2].title == "Task 3"
        assert all_tasks[2].description is None

    def test_add_task_then_retrieve_by_id(self):
        """Test adding a task and retrieving it by its ID."""
        service = TaskService()

        original_task = service.add_task("Test Task", "Test Description")

        retrieved_task = service.get_task_by_id(original_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title
        assert retrieved_task.description == original_task.description
        assert retrieved_task.completed == original_task.completed

    def test_add_task_with_same_content_creates_separate_ids(self):
        """Test adding tasks with same content creates separate IDs."""
        service = TaskService()

        task1 = service.add_task("Same Title", "Same Description")
        task2 = service.add_task("Same Title", "Same Description")

        assert task1.id != task2.id
        assert task1.title == task2.title
        assert task1.description == task2.description

    def test_add_task_increments_internal_counter(self):
        """Test that adding tasks increments the internal ID counter."""
        service = TaskService()

        task1 = service.add_task("First Task")
        task2 = service.add_task("Second Task")
        task3 = service.add_task("Third Task")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_with_long_description(self):
        """Test adding a task with a long description."""
        service = TaskService()
        long_description = "A" * 500  # 500 characters, within the 1000 limit

        task = service.add_task("Long Description Task", long_description)

        assert task.description == long_description