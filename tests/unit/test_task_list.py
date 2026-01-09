"""
Unit tests for the TaskList manager.
"""

import pytest
from src.models.task_list import TaskList
from src.models.task import Task


class TestTaskList:
    """Tests for the TaskList manager."""

    def test_initial_state(self):
        """Test initial state of TaskList."""
        task_list = TaskList()

        assert len(task_list) == 0
        assert task_list.get_all_tasks() == []

    def test_add_task_creates_unique_ids(self):
        """Test adding tasks creates unique IDs."""
        task_list = TaskList()

        task1 = task_list.add_task("Task 1")
        task2 = task_list.add_task("Task 2")

        assert task1.id == 1
        assert task2.id == 2
        assert len(task_list) == 2

    def test_add_task_with_description(self):
        """Test adding task with description."""
        task_list = TaskList()

        task = task_list.add_task("Task Title", "Task Description")

        assert task.title == "Task Title"
        assert task.description == "Task Description"
        assert task.completed is False

    def test_get_all_tasks_returns_copy(self):
        """Test get_all_tasks returns a copy of the internal list."""
        task_list = TaskList()
        task_list.add_task("Task 1")

        tasks_copy = task_list.get_all_tasks()

        # Modifying the copy shouldn't affect the original
        tasks_copy.clear()

        assert len(task_list) == 1

    def test_get_task_by_id_finds_existing_task(self):
        """Test getting task by ID finds existing task."""
        task_list = TaskList()
        task = task_list.add_task("Task Title")

        found_task = task_list.get_task_by_id(task.id)

        assert found_task is not None
        assert found_task.id == task.id
        assert found_task.title == task.title

    def test_get_task_by_id_returns_none_for_nonexistent(self):
        """Test getting task by ID returns None for nonexistent task."""
        task_list = TaskList()
        task_list.add_task("Task Title")

        found_task = task_list.get_task_by_id(999)

        assert found_task is None

    def test_update_task_success(self):
        """Test updating existing task."""
        task_list = TaskList()
        task = task_list.add_task("Original Title", "Original Description")

        result = task_list.update_task(task.id, "New Title", "New Description")

        assert result is True
        assert task.title == "New Title"
        assert task.description == "New Description"

    def test_update_task_nonexistent_returns_false(self):
        """Test updating nonexistent task returns False."""
        task_list = TaskList()

        result = task_list.update_task(999, "New Title")

        assert result is False

    def test_delete_task_success(self):
        """Test deleting existing task."""
        task_list = TaskList()
        task = task_list.add_task("Task Title")

        result = task_list.delete_task(task.id)

        assert result is True
        assert len(task_list) == 0
        assert task_list.get_task_by_id(task.id) is None

    def test_delete_task_nonexistent_returns_false(self):
        """Test deleting nonexistent task returns False."""
        task_list = TaskList()

        result = task_list.delete_task(999)

        assert result is False

    def test_toggle_task_completion_success(self):
        """Test toggling task completion status."""
        task_list = TaskList()
        task = task_list.add_task("Task Title")

        # Initially should be False
        assert task.completed is False

        result = task_list.toggle_task_completion(task.id)

        assert result is True
        assert task.completed is True

    def test_toggle_task_completion_nonexistent_returns_false(self):
        """Test toggling nonexistent task returns False."""
        task_list = TaskList()

        result = task_list.toggle_task_completion(999)

        assert result is False

    def test_len_returns_correct_count(self):
        """Test len() returns correct task count."""
        task_list = TaskList()
        task_list.add_task("Task 1")
        task_list.add_task("Task 2")

        assert len(task_list) == 2

        task_list.add_task("Task 3")

        assert len(task_list) == 3