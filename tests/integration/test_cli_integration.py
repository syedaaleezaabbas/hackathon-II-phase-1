"""
Integration tests for the CLI application functionality
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.todo_app import TodoApp
from src.services.task_service import TaskService


class TestCLIIntegration:
    """
    Integration tests for the CLI application
    """

    def setup_method(self):
        """
        Set up a fresh TodoApp instance for each test
        """
        self.app = TodoApp()
        # Clear any existing tasks to ensure clean test state
        # Note: Since we don't have direct access to clear the task list,
        # we'll test with the understanding that each test works independently

    def test_add_task_integration(self):
        """
        Test adding a task through the CLI flow
        """
        # Mock user input for adding a task
        user_inputs = [
            "1",  # Menu option: Add Task
            "Test Task Title",  # Task title
            "Test Task Description",  # Task description
            "6"  # Menu option: Exit
        ]

        with patch('builtins.input', side_effect=user_inputs), \
             patch('sys.stdout', new_callable=StringIO) as mock_stdout:

            # Run the app until exit
            self.app.running = True
            while self.app.running:
                choice = self.app.get_user_choice()

                if choice == 1:
                    self.app.handle_add_task()
                elif choice == 6:
                    self.app.handle_exit()
                    break

        # Verify the task was added
        tasks = self.app.task_service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Test Task Title"
        assert tasks[0].description == "Test Task Description"
        assert tasks[0].completed is False

    def test_view_tasks_integration(self):
        """
        Test viewing tasks through the CLI flow
        """
        # First add a task
        self.app.task_service.add_task("Test Task", "Test Description")

        # Mock user input for viewing tasks
        user_inputs = [
            "2",  # Menu option: View Tasks
            "6"   # Menu option: Exit
        ]

        with patch('builtins.input', side_effect=user_inputs), \
             patch('sys.stdout', new_callable=StringIO) as mock_stdout:

            # Run the app until exit
            self.app.running = True
            while self.app.running:
                choice = self.app.get_user_choice()

                if choice == 2:
                    self.app.handle_view_tasks()
                elif choice == 6:
                    self.app.handle_exit()
                    break

        # Verify the task exists
        tasks = self.app.task_service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Test Task"

    def test_update_task_integration(self):
        """
        Test updating a task through the CLI flow
        """
        # First add a task
        task = self.app.task_service.add_task("Original Title", "Original Description")

        # Mock user input for updating the task
        user_inputs = [
            "3",  # Menu option: Update Task
            str(task.id),  # Task ID
            "Updated Title",  # New title
            "Updated Description",  # New description
            "6"   # Menu option: Exit
        ]

        with patch('builtins.input', side_effect=user_inputs), \
             patch('sys.stdout', new_callable=StringIO) as mock_stdout:

            # Run the app until exit
            self.app.running = True
            while self.app.running:
                choice = self.app.get_user_choice()

                if choice == 3:
                    self.app.handle_update_task()
                elif choice == 6:
                    self.app.handle_exit()
                    break

        # Verify the task was updated
        updated_task = self.app.task_service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

    def test_delete_task_integration(self):
        """
        Test deleting a task through the CLI flow
        """
        # First add a task
        task = self.app.task_service.add_task("Task to Delete", "Description")

        # Mock user input for deleting the task (with confirmation)
        user_inputs = [
            "4",  # Menu option: Delete Task
            str(task.id),  # Task ID
            "y",  # Confirm deletion
            "6"   # Menu option: Exit
        ]

        with patch('builtins.input', side_effect=user_inputs), \
             patch('sys.stdout', new_callable=StringIO) as mock_stdout:

            # Run the app until exit
            self.app.running = True
            while self.app.running:
                choice = self.app.get_user_choice()

                if choice == 4:
                    self.app.handle_delete_task()
                elif choice == 6:
                    self.app.handle_exit()
                    break

        # Verify the task was deleted
        deleted_task = self.app.task_service.get_task_by_id(task.id)
        assert deleted_task is None

    def test_toggle_task_completion_integration(self):
        """
        Test toggling task completion through the CLI flow
        """
        # First add a task (without completed parameter)
        task = self.app.task_service.add_task("Test Task")

        # Verify initial state
        assert task.completed is False

        # Mock user input for toggling task completion
        user_inputs = [
            "5",  # Menu option: Mark Task Complete / Incomplete
            str(task.id),  # Task ID
            "6"   # Menu option: Exit
        ]

        with patch('builtins.input', side_effect=user_inputs), \
             patch('sys.stdout', new_callable=StringIO) as mock_stdout:

            # Run the app until exit
            self.app.running = True
            while self.app.running:
                choice = self.app.get_user_choice()

                if choice == 5:
                    self.app.handle_toggle_task_completion()
                elif choice == 6:
                    self.app.handle_exit()
                    break

        # Verify the task completion status was toggled
        updated_task = self.app.task_service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is True  # Should now be True (was False initially)

    def test_full_workflow_integration(self):
        """
        Test a full workflow: add, view, update, toggle, delete
        """
        # Mock user input for a full workflow
        user_inputs = [
            "1",  # Add Task
            "Workflow Test Task",  # Title
            "Workflow Description",  # Description
            "2",  # View Tasks
            "3",  # Update Task
            "1",  # Task ID
            "Updated Workflow Task",  # New Title
            "Updated Description",  # New Description
            "5",  # Toggle Completion
            "1",  # Task ID
            "2",  # View Tasks again
            "4",  # Delete Task
            "1",  # Task ID
            "y",  # Confirm deletion
            "6"   # Exit
        ]

        with patch('builtins.input', side_effect=user_inputs), \
             patch('sys.stdout', new_callable=StringIO):

            # Run the app until exit
            self.app.running = True
            while self.app.running:
                choice = self.app.get_user_choice()

                if choice == 1:
                    self.app.handle_add_task()
                elif choice == 2:
                    self.app.handle_view_tasks()
                elif choice == 3:
                    self.app.handle_update_task()
                elif choice == 4:
                    self.app.handle_delete_task()
                elif choice == 5:
                    self.app.handle_toggle_task_completion()
                elif choice == 6:
                    self.app.handle_exit()
                    break

        # Verify the final state: no tasks should remain
        tasks = self.app.task_service.get_all_tasks()
        assert len(tasks) == 0