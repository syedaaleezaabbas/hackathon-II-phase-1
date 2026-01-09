"""
Constants for the Todo App Phase 1
"""

# Application constants
APP_NAME = "Todo Application"
WELCOME_MESSAGES = [
    "✨ Welcome to Todo In-Memory Python Console App",
    "🌸 Welcome to your personal task manager"
]

# ANSI color codes for formatting
COLOR_RESET = '\033[0m'
COLOR_GREEN = '\033[32m'
COLOR_RED = '\033[31m'
COLOR_YELLOW = '\033[33m'
COLOR_BLUE = '\033[34m'
COLOR_BOLD = '\033[1m'

# Menu options
MENU_OPTIONS = {
    1: "Add Task",
    2: "View Tasks",
    3: "Update Task",
    4: "Delete Task",
    5: "Mark Task Complete / Incomplete",
    6: "Exit"
}

# Default values
DEFAULT_COMPLETED_STATUS = False