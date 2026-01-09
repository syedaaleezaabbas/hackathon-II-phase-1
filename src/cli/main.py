#!/usr/bin/env python3
"""
Command-line interface for the Todo application.
"""

import argparse
import sys
import os
from typing import Optional

# Add the project root to the Python path to allow imports
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.dirname(os.path.dirname(current_dir))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from src.services.task_service import TaskService
from src.lib.utils import format_task_display


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """

    def __init__(self):
        """
        Initialize the CLI with a TaskService.
        """
        self.service = TaskService()

    def run(self):
        """
        Run the CLI application.
        """
        parser = argparse.ArgumentParser(
            description="Todo Application - Manage your tasks from the command line"
        )
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new task')
        add_parser.add_argument('--title', required=True, help='Task title')
        add_parser.add_argument('--description', required=False, help='Task description')

        # List command
        list_parser = subparsers.add_parser('list', help='List all tasks')

        # Update command
        update_parser = subparsers.add_parser('update', help='Update an existing task')
        update_parser.add_argument('--id', type=int, required=True, help='Task ID')
        update_parser.add_argument('--title', required=False, help='New task title')
        update_parser.add_argument('--description', required=False, help='New task description')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('--id', type=int, required=True, help='Task ID')

        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark a task as complete')
        complete_parser.add_argument('--id', type=int, required=True, help='Task ID')

        # Incomplete command
        incomplete_parser = subparsers.add_parser('incomplete', help='Mark a task as incomplete')
        incomplete_parser.add_argument('--id', type=int, required=True, help='Task ID')

        # Parse arguments
        args = parser.parse_args()

        # Execute the appropriate command
        if args.command == 'add':
            self.handle_add(args.title, args.description)
        elif args.command == 'list':
            self.handle_list()
        elif args.command == 'update':
            self.handle_update(args.id, args.title, args.description)
        elif args.command == 'delete':
            self.handle_delete(args.id)
        elif args.command == 'complete':
            self.handle_complete(args.id)
        elif args.command == 'incomplete':
            self.handle_incomplete(args.id)
        else:
            parser.print_help()

    def handle_add(self, title: str, description: Optional[str] = None):
        """
        Handle the add command.

        Args:
            title (str): Task title
            description (str, optional): Task description
        """
        try:
            task = self.service.add_task(title, description)
            print(f"Task added successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {'Completed' if task.completed else 'Incomplete'}")
        except Exception as e:
            print(f"Error adding task: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_list(self):
        """
        Handle the list command.
        """
        try:
            tasks = self.service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
                return

            print(f"Found {len(tasks)} task(s):")
            print("-" * 50)
            for task in tasks:
                print(format_task_display(task))
                print("-" * 50)
        except Exception as e:
            print(f"Error listing tasks: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_update(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None):
        """
        Handle the update command.

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        try:
            # Check if at least one field is provided for update
            if title is None and description is None:
                print("Error: Please provide at least one field to update (--title or --description)", file=sys.stderr)
                sys.exit(1)

            success = self.service.update_task(task_id, title, description)
            if success:
                print(f"Task {task_id} updated successfully!")
                updated_task = self.service.get_task_by_id(task_id)
                if updated_task:
                    print(format_task_display(updated_task))
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error updating task: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_delete(self, task_id: int):
        """
        Handle the delete command.

        Args:
            task_id (int): ID of the task to delete
        """
        try:
            success = self.service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully!")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error deleting task: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_complete(self, task_id: int):
        """
        Handle the complete command.

        Args:
            task_id (int): ID of the task to mark as complete
        """
        try:
            success = self.service.toggle_task_completion(task_id)
            if success:
                print(f"Task {task_id} marked as complete!")
                updated_task = self.service.get_task_by_id(task_id)
                if updated_task:
                    print(format_task_display(updated_task))
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error marking task as complete: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_incomplete(self, task_id: int):
        """
        Handle the incomplete command.

        Args:
            task_id (int): ID of the task to mark as incomplete
        """
        try:
            success = self.service.toggle_task_completion(task_id)
            if success:
                print(f"Task {task_id} marked as incomplete!")
                updated_task = self.service.get_task_by_id(task_id)
                if updated_task:
                    print(format_task_display(updated_task))
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error marking task as incomplete: {e}", file=sys.stderr)
            sys.exit(1)


def main():
    """
    Main entry point for the CLI application.
    """
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()