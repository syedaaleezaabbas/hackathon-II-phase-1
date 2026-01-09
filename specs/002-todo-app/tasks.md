# Tasks: Todo App Phase 1

**Feature**: Todo App Phase 1 - Command-line Todo application with in-memory storage
**Branch**: 002-todo-app
**Generated**: 2026-01-09
**Input**: Feature specification, implementation plan, data model, and contracts from `/specs/002-todo-app/`

## Implementation Strategy

**MVP First**: Start with User Story 1 (Add Task) to create a minimal working application, then incrementally add functionality.

**Incremental Delivery**: Each user story builds on the previous ones, creating a continuously functional application.

## Dependencies

User stories can largely be developed in parallel since they all operate on the same underlying TaskService. The foundational components (Task model, TaskService) must be completed first.

**Story Dependency Order**: Foundational components → US1 → US2 → US3 → US4 → US5

## Parallel Execution Examples

Each user story has independent components that can be developed in parallel:
- **US1**: Task model + TaskService.add_task() + CLI menu option for adding
- **US2**: TaskService.get_all_tasks() + CLI menu option for viewing + display formatting
- **US3**: TaskService.update_task() + CLI menu option for updating + validation
- **US4**: TaskService.delete_task() + CLI menu option for deleting + error handling
- **US5**: TaskService.toggle_task_completion() + CLI menu option for toggling + visual indicators

---

## Phase 1: Setup

### Goal
Initialize the project structure and create foundational files needed for all user stories.

### Independent Test Criteria
Project structure exists and basic Python files can be imported without errors.

### Tasks

- [X] T001 Create project directory structure: src/models/, src/services/, src/cli/, src/lib/, tests/unit/, tests/integration/, tests/contract/
- [X] T002 Create basic __init__.py files in all directories to make them Python packages
- [X] T003 [P] Create constants file at src/lib/constants.py with application constants
- [X] T004 [P] Set up basic pytest configuration with sample test file

---

## Phase 2: Foundational Components

### Goal
Create the core data model and service layer that all user stories will depend on.

### Independent Test Criteria
Core Task model and TaskService can be instantiated and basic operations work without errors.

### Tasks

- [X] T005 Create Task data model in src/models/task.py with id, title, description, completed fields
- [X] T006 Implement Task validation in src/models/task.py to enforce non-empty title
- [X] T007 Create TaskService in src/services/task_service.py with in-memory storage
- [X] T008 Implement add_task method in src/services/task_service.py with auto-ID generation
- [X] T009 Implement get_all_tasks method in src/services/task_service.py
- [X] T010 Implement get_task method in src/services/task_service.py with error handling
- [X] T011 Implement update_task method in src/services/task_service.py with validation
- [X] T012 Implement delete_task method in src/services/task_service.py with error handling
- [X] T013 Implement toggle_task_completion method in src/services/task_service.py
- [X] T014 Create unit tests for Task model in tests/unit/test_task_model.py
- [X] T015 Create unit tests for TaskService in tests/unit/test_task_service.py

---

## Phase 3: User Story 1 - Add New Task (Priority: P1)

### Goal
As a user, I want to add a new task to my todo list so that I can keep track of what I need to do.

### Independent Test Criteria
Can run the command to add a task and verify it appears in the task list, delivering the core value of task storage.

### Acceptance Scenarios
1. Given I am using the todo app, When I enter a command to add a task with a title, Then the task appears in my task list with a unique ID and default incomplete status
2. Given I am using the todo app, When I enter a command to add a task with a title and description, Then the task appears in my task list with both title and description preserved

### Tasks

- [X] T016 [US1] Create CLI input handler for adding tasks in src/cli/todo_app.py
- [X] T017 [US1] Implement add task menu option (option 1) in src/cli/todo_app.py
- [X] T018 [US1] Add user prompts for task title and description in src/cli/todo_app.py
- [X] T019 [US1] Call TaskService.add_task() from CLI when adding tasks in src/cli/todo_app.py
- [X] T020 [US1] Handle validation errors when title is empty in src/cli/todo_app.py
- [X] T021 [US1] Display success message after task is added in src/cli/todo_app.py
- [X] T022 [US1] Create integration test for adding tasks in tests/integration/test_cli_integration.py
- [X] T023 [US1] Test that added task appears with unique ID and completed=False in tests/unit/test_task_service.py

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

### Goal
As a user, I want to view all my tasks so that I can see what I need to do and track my progress.

### Independent Test Criteria
Can add tasks and then view them, delivering the core value of task visibility.

### Acceptance Scenarios
1. Given I have added multiple tasks to my todo list, When I enter a command to view all tasks, Then all tasks are displayed with their ID, title, and completion status
2. Given I have tasks with different completion statuses, When I view all tasks, Then completed tasks are clearly marked differently from incomplete tasks

### Tasks

- [X] T024 [US2] Implement view tasks menu option (option 2) in src/cli/todo_app.py
- [X] T025 [US2] Call TaskService.get_all_tasks() from CLI when viewing tasks in src/cli/todo_app.py
- [X] T026 [US2] Format task display with ID, title, and completion status in src/cli/todo_app.py
- [X] T027 [US2] Add visual indicators for completed vs incomplete tasks using ANSI codes in src/cli/todo_app.py
- [X] T028 [US2] Handle case when no tasks exist in src/cli/todo_app.py
- [X] T029 [US2] Create integration test for viewing tasks in tests/integration/test_cli_integration.py
- [X] T030 [US2] Test display formatting for different completion statuses in tests/unit/test_task_service.py

---

## Phase 5: User Story 3 - Update Existing Task (Priority: P2)

### Goal
As a user, I want to update an existing task so that I can modify its details without recreating it.

### Independent Test Criteria
Can update a task and verify changes are reflected, delivering value of task maintenance.

### Acceptance Scenarios
1. Given I have a task in my list, When I enter a command to update its title or description using its ID, Then the task is updated with the new information
2. Given I try to update a non-existent task, When I enter an invalid task ID, Then an appropriate error message is displayed

### Tasks

- [X] T031 [US3] Implement update task menu option (option 3) in src/cli/todo_app.py
- [X] T032 [US3] Prompt user for task ID when updating in src/cli/todo_app.py
- [X] T033 [US3] Prompt user for new title and description when updating in src/cli/todo_app.py
- [X] T034 [US3] Call TaskService.update_task() from CLI when updating tasks in src/cli/todo_app.py
- [X] T035 [US3] Handle error when trying to update non-existent task in src/cli/todo_app.py
- [X] T036 [US3] Display success message after task is updated in src/cli/todo_app.py
- [X] T037 [US3] Create integration test for updating tasks in tests/integration/test_cli_integration.py
- [X] T038 [US3] Test error handling for non-existent task updates in tests/unit/test_task_service.py

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

### Goal
As a user, I want to delete tasks I no longer need so that my todo list stays organized.

### Independent Test Criteria
Can delete a task and verify it's removed, delivering value of list organization.

### Acceptance Scenarios
1. Given I have a task in my list, When I enter a command to delete it using its ID, Then the task is removed from the list
2. Given I try to delete a non-existent task, When I enter an invalid task ID, Then an appropriate error message is displayed

### Tasks

- [X] T039 [US4] Implement delete task menu option (option 4) in src/cli/todo_app.py
- [X] T040 [US4] Prompt user for task ID when deleting in src/cli/todo_app.py
- [X] T041 [US4] Call TaskService.delete_task() from CLI when deleting tasks in src/cli/todo_app.py
- [X] T042 [US4] Handle error when trying to delete non-existent task in src/cli/todo_app.py
- [X] T043 [US4] Display success message after task is deleted in src/cli/todo_app.py
- [X] T044 [US4] Create integration test for deleting tasks in tests/integration/test_cli_integration.py
- [X] T045 [US4] Test error handling for non-existent task deletions in tests/unit/test_task_service.py

---

## Phase 7: User Story 5 - Mark Task Complete (Priority: P1)

### Goal
As a user, I want to mark tasks as completed so that I can track my progress and focus on remaining tasks.

### Independent Test Criteria
Can mark tasks as complete/incomplete and verify status changes, delivering value of progress tracking.

### Acceptance Scenarios
1. Given I have an incomplete task, When I enter a command to mark it as complete using its ID, Then the task's status is updated to completed
2. Given I have a completed task, When I enter a command to mark it as incomplete using its ID, Then the task's status is updated to incomplete

### Tasks

- [X] T046 [US5] Implement mark task complete/incomplete menu option (option 5) in src/cli/todo_app.py
- [X] T047 [US5] Prompt user for task ID when toggling completion in src/cli/todo_app.py
- [X] T048 [US5] Call TaskService.toggle_task_completion() from CLI when toggling status in src/cli/todo_app.py
- [X] T049 [US5] Handle error when trying to toggle non-existent task in src/cli/todo_app.py
- [X] T050 [US5] Display success message after task completion status is toggled in src/cli/todo_app.py
- [X] T051 [US5] Create integration test for toggling task completion in tests/integration/test_cli_integration.py
- [X] T052 [US5] Test that completion status properly toggles between True and False in tests/unit/test_task_service.py

---

## Phase 8: Main Application & Menu Flow

### Goal
Create the main application loop with menu system and exit functionality.

### Independent Test Criteria
Application starts, shows menu, allows selection of options, and exits cleanly when requested.

### Acceptance Scenarios
1. Given the application is started, When user sees the startup screen, Then they see welcome messages and menu options
2. Given user selects an option, When they complete the operation, Then they return to the main menu
3. Given user selects exit option, When they confirm, Then the application terminates gracefully

### Tasks

- [X] T053 Create main application entry point in src/cli/todo_app.py with welcome messages
- [X] T054 Implement main menu display with options 1-6 in src/cli/todo_app.py
- [X] T055 Implement menu loop that returns to main menu after each operation in src/cli/todo_app.py
- [X] T056 Implement exit functionality (option 6) in src/cli/todo_app.py
- [X] T057 Add input validation for menu selection in src/cli/todo_app.py
- [X] T058 Display error messages for invalid menu selections in src/cli/todo_app.py
- [X] T059 Implement graceful error handling that keeps app running in src/cli/todo_app.py
- [X] T060 Add ANSI color formatting to improve readability in src/cli/todo_app.py

---

## Phase 9: Polish & Cross-Cutting Concerns

### Goal
Complete the application with error handling, validation, and user experience enhancements.

### Independent Test Criteria
Application handles all edge cases gracefully and provides good user experience.

### Acceptance Scenarios
1. Given user enters invalid input, When operation is processed, Then appropriate error message is shown without crashing
2. Given user performs any operation, When completed, Then application returns to main menu and remains responsive

### Tasks

- [X] T061 Add comprehensive input validation throughout CLI in src/cli/todo_app.py
- [X] T062 Implement error boundaries to prevent crashes in src/cli/todo_app.py
- [X] T063 Add proper error messages for all failure scenarios in src/cli/todo_app.py
- [X] T064 Add ANSI color codes for success, error, and info messages in src/cli/todo_app.py
- [X] T065 Test all error handling paths in tests/integration/test_cli_integration.py
- [X] T066 Run full integration test of all user stories together in tests/integration/test_cli_integration.py
- [X] T067 Verify all functional requirements (FR-001 through FR-010) are met in tests/
- [X] T068 Update quickstart guide with final instructions in specs/002-todo-app/quickstart.md
- [X] T069 Run complete test suite to verify no regressions