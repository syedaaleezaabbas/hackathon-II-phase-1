"""
Utility functions for the Todo application.
"""

def format_task_display(task) -> str:
    """
    Format a task for display in the CLI.

    Args:
        task: A task object with id, title, description, and completed attributes

    Returns:
        str: Formatted string representation of the task
    """
    status = "X" if getattr(task, 'completed', False) else "O"
    title = getattr(task, 'title', 'No Title')
    task_id = getattr(task, 'id', 'No ID')

    # Get description if it exists and is not None
    description = getattr(task, 'description', None)
    desc_str = f"\n    Description: {description}" if description else ""

    return f"[{status}] ID: {task_id} - {title}{desc_str}"


def is_valid_task_id(task_id: str) -> bool:
    """
    Check if a task ID is valid (positive integer).

    Args:
        task_id (str): The task ID to validate

    Returns:
        bool: True if valid, False otherwise
    """
    try:
        num_id = int(task_id)
        return num_id > 0
    except (ValueError, TypeError):
        return False