---
description: "Task list for Todo App Phase 1 implementation"
---

# Tasks: Todo App Phase 1

**Input**: Design documents from `/specs/001-todo-app-phase-1/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as specified in the functional requirements.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths adjusted based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Initialize Python project with proper directory structure
- [X] T003 [P] Create src/models/, src/services/, src/cli/, src/lib/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task model in src/models/task.py
- [X] T005 Create TaskList manager in src/models/task_list.py
- [X] T006 [P] Create utils module in src/lib/utils.py
- [X] T007 Create TaskService in src/services/task_service.py
- [X] T008 Setup error handling infrastructure in src/lib/errors.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with required title and optional description, assigning unique IDs automatically.

**Independent Test**: Can run the command to add a task and verify it appears in the task list with unique ID and default incomplete status.

### Tests for User Story 1 (OPTIONAL - included based on requirements) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T009 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [X] T010 [P] [US1] Unit test for TaskList manager in tests/unit/test_task_list.py
- [X] T011 [P] [US1] Contract test for add command in tests/contract/test_add_command.py
- [X] T012 [P] [US1] Integration test for add task journey in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T013 [US1] Implement Task model with id, title, description, completed fields in src/models/task.py
- [X] T014 [US1] Implement TaskList manager with add_task functionality in src/models/task_list.py
- [X] T015 [US1] Implement add_task method in TaskService in src/services/task_service.py
- [X] T016 [US1] Implement add command in CLI interface in src/cli/main.py
- [X] T017 [US1] Add validation for required title in src/services/task_service.py
- [X] T018 [US1] Add unique ID assignment in src/models/task_list.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks with ID, title, and completion status clearly displayed.

**Independent Test**: Can add tasks and then view them to see all tasks displayed with ID, title, and completion status.

### Tests for User Story 2 (OPTIONAL - included based on requirements) ⚠️

- [X] T019 [P] [US2] Contract test for list command in tests/contract/test_list_command.py
- [X] T020 [P] [US2] Integration test for view tasks journey in tests/integration/test_view_tasks.py

### Implementation for User Story 2

- [X] T021 [US2] Implement get_all_tasks method in TaskList manager in src/models/task_list.py
- [X] T022 [US2] Implement get_all_tasks method in TaskService in src/services/task_service.py
- [X] T023 [US2] Implement list command in CLI interface in src/cli/main.py
- [X] T024 [US2] Add display formatting for tasks with clear completion status indicators in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 5 - Mark Task Complete (Priority: P1)

**Goal**: Enable users to toggle the completion status of tasks using the task ID.

**Independent Test**: Can mark tasks as complete/incomplete and verify status changes are reflected correctly.

### Tests for User Story 5 (OPTIONAL - included based on requirements) ⚠️

- [X] T025 [P] [US5] Contract test for complete command in tests/contract/test_complete_command.py
- [X] T026 [P] [US5] Contract test for incomplete command in tests/contract/test_incomplete_command.py
- [X] T027 [P] [US5] Integration test for mark task complete journey in tests/integration/test_mark_complete.py

### Implementation for User Story 5

- [X] T028 [US5] Implement toggle_completion method in Task model in src/models/task.py
- [X] T029 [US5] Implement update_task method in TaskList manager in src/models/task_list.py
- [X] T030 [US5] Implement toggle_task_completion method in TaskService in src/services/task_service.py
- [X] T031 [US5] Implement complete command in CLI interface in src/cli/main.py
- [X] T032 [US5] Implement incomplete command in CLI interface in src/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, and 5 should all work independently

---

## Phase 6: User Story 3 - Update Existing Task (Priority: P2)

**Goal**: Enable users to update the title and description of existing tasks using the task ID.

**Independent Test**: Can update a task and verify changes are reflected correctly.

### Tests for User Story 3 (OPTIONAL - included based on requirements) ⚠️

- [X] T033 [P] [US3] Contract test for update command in tests/contract/test_update_command.py
- [X] T034 [P] [US3] Integration test for update task journey in tests/integration/test_update_task.py

### Implementation for User Story 3

- [X] T035 [US3] Implement update_task method in TaskList manager in src/models/task_list.py
- [X] T036 [US3] Implement update_task method in TaskService in src/services/task_service.py
- [X] T037 [US3] Implement update command in CLI interface in src/cli/main.py
- [X] T038 [US3] Add error handling for non-existent task IDs in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2, 3, and 5 should all work independently

---

## Phase 7: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete tasks using the task ID.

**Independent Test**: Can delete a task and verify it's removed from the list.

### Tests for User Story 4 (OPTIONAL - included based on requirements) ⚠️

- [X] T039 [P] [US4] Contract test for delete command in tests/contract/test_delete_command.py
- [X] T040 [P] [US4] Integration test for delete task journey in tests/integration/test_delete_task.py

### Implementation for User Story 4

- [X] T041 [US4] Implement delete_task method in TaskList manager in src/models/task_list.py
- [X] T042 [US4] Implement delete_task method in TaskService in src/services/task_service.py
- [X] T043 [US4] Implement delete command in CLI interface in src/cli/main.py
- [X] T044 [US4] Add error handling for non-existent task IDs in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T045 [P] Add comprehensive error handling across all commands in src/cli/main.py
- [X] T046 [P] Add input validation for all CLI commands in src/cli/main.py
- [X] T047 [P] Add user-friendly error messages for all error scenarios in src/lib/errors.py
- [X] T048 [P] Add help documentation to CLI commands in src/cli/main.py
- [X] T049 [P] Add logging for all operations in src/services/task_service.py
- [X] T050 [P] Additional unit tests for edge cases in tests/unit/
- [X] T051 [P] Documentation updates in README.md
- [X] T052 Run quickstart validation and ensure all commands work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/test_task.py"
Task: "Unit test for TaskList manager in tests/unit/test_task_list.py"
Task: "Contract test for add command in tests/contract/test_add_command.py"
Task: "Integration test for add task journey in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/models/task.py"
Task: "Create TaskList manager in src/models/task_list.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 5 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 4 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 5
   - Developer D: User Story 3
   - Developer E: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence