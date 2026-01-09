"""
Main CLI application for the Todo App Phase 1
"""
import sys
from typing import Optional

from src.models.task import Task
from src.services.task_service import TaskService
from src.lib.constants import (
    APP_NAME,
    WELCOME_MESSAGES,
    MENU_OPTIONS,
    COLOR_GREEN,
    COLOR_RED,
    COLOR_YELLOW,
    COLOR_BLUE,
    COLOR_BOLD,
    COLOR_RESET
)


class TodoApp:
    """
    Main CLI application class for the Todo App
    """

    def __init__(self):
        """
        Initialize the Todo App with a task service
        """
        self.task_service = TaskService()
        self.running = True

    def display_welcome(self):
        """
        Display welcome messages and application title
        """
        print()
        for message in WELCOME_MESSAGES:
            print(f"{COLOR_GREEN}{message}{COLOR_RESET}")

        print()
        print(f"{COLOR_BOLD}{'=' * 10} {APP_NAME} {'=' * 10}{COLOR_RESET}")
        print()

    def display_menu(self):
        """
        Display the main menu options
        """
        print()
        for option_num, option_text in MENU_OPTIONS.items():
            print(f"{option_num}. {option_text}")
        print()

    def get_user_choice(self) -> int:
        """
        Get and validate user menu choice

        Returns:
            int: The user's menu choice (1-6)
        """
        while True:
            try:
                choice = input(f"{COLOR_BLUE}Enter your choice (1–6): {COLOR_RESET}").strip()
                choice_int = int(choice)
                if 1 <= choice_int <= 6:
                    return choice_int
                else:
                    print(f"{COLOR_RED}Invalid choice. Please enter a number between 1 and 6.{COLOR_RESET}")
            except ValueError:
                print(f"{COLOR_RED}Invalid input. Please enter a number.{COLOR_RESET}")

    def handle_add_task(self):
        """
        Handle adding a new task
        """
        print(f"\n{COLOR_BOLD}Add New Task{COLOR_RESET}")

        title = input("Enter task title: ").strip()
        if not title:
            print(f"{COLOR_RED}Task title cannot be empty.{COLOR_RESET}")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:
            description = None

        try:
            task = self.task_service.add_task(title, description)
            print(f"{COLOR_GREEN}Task added successfully! ID: {task.id}{COLOR_RESET}")
        except Exception as e:
            print(f"{COLOR_RED}Error adding task: {str(e)}{COLOR_RESET}")

    def handle_view_tasks(self):
        """
        Handle viewing all tasks
        """
        print(f"\n{COLOR_BOLD}All Tasks{COLOR_RESET}")

        tasks = self.task_service.get_all_tasks()
        if not tasks:
            print(f"{COLOR_YELLOW}No tasks found.{COLOR_RESET}")
            return

        for task in tasks:
            status = "✓" if task.completed else "○"
            status_color = COLOR_GREEN if task.completed else COLOR_YELLOW
            print(f"{COLOR_BOLD}ID: {task.id}{COLOR_RESET} - {status_color}[{status}]{COLOR_RESET} {task.title}")
            if task.description:
                print(f"    Description: {task.description}")
        print()

    def handle_update_task(self):
        """
        Handle updating an existing task
        """
        print(f"\n{COLOR_BOLD}Update Task{COLOR_RESET}")

        try:
            task_id_str = input("Enter task ID to update: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print(f"{COLOR_RED}Invalid task ID. Please enter a number.{COLOR_RESET}")
            return

        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"{COLOR_RED}Task with ID {task_id} not found.{COLOR_RESET}")
            return

        print(f"Current task: {existing_task.title}")
        if existing_task.description:
            print(f"Current description: {existing_task.description}")

        new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
        new_title = new_title if new_title else None

        new_description = input(f"Enter new description (press Enter to keep current): ").strip()
        new_description = new_description if new_description else None

        try:
            updated = self.task_service.update_task(task_id, new_title, new_description)
            if updated:
                print(f"{COLOR_GREEN}Task updated successfully!{COLOR_RESET}")
            else:
                print(f"{COLOR_RED}Failed to update task.{COLOR_RESET}")
        except Exception as e:
            print(f"{COLOR_RED}Error updating task: {str(e)}{COLOR_RESET}")

    def handle_delete_task(self):
        """
        Handle deleting a task
        """
        print(f"\n{COLOR_BOLD}Delete Task{COLOR_RESET}")

        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print(f"{COLOR_RED}Invalid task ID. Please enter a number.{COLOR_RESET}")
            return

        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"{COLOR_RED}Task with ID {task_id} not found.{COLOR_RESET}")
            return

        confirm = input(f"Are you sure you want to delete task '{existing_task.title}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            deleted = self.task_service.delete_task(task_id)
            if deleted:
                print(f"{COLOR_GREEN}Task deleted successfully!{COLOR_RESET}")
            else:
                print(f"{COLOR_RED}Failed to delete task.{COLOR_RESET}")
        else:
            print("Task deletion cancelled.")

    def handle_toggle_task_completion(self):
        """
        Handle toggling task completion status
        """
        print(f"\n{COLOR_BOLD}Toggle Task Completion{COLOR_RESET}")

        try:
            task_id_str = input("Enter task ID to toggle: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print(f"{COLOR_RED}Invalid task ID. Please enter a number.{COLOR_RESET}")
            return

        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"{COLOR_RED}Task with ID {task_id} not found.{COLOR_RESET}")
            return

        toggled = self.task_service.toggle_task_completion(task_id)
        if toggled:
            new_status = "completed" if existing_task.completed else "incomplete"
            print(f"{COLOR_GREEN}Task marked as {new_status}!{COLOR_RESET}")
        else:
            print(f"{COLOR_RED}Failed to toggle task completion.{COLOR_RESET}")

    def handle_exit(self):
        """
        Handle exiting the application
        """
        print(f"\n{COLOR_GREEN}Thank you for using {APP_NAME}! Goodbye!{COLOR_RESET}")
        self.running = False

    def run(self):
        """
        Main application loop
        """
        self.display_welcome()

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_toggle_task_completion()
            elif choice == 6:
                self.handle_exit()


def main():
    """
    Main entry point for the application
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()