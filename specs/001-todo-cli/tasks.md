# Tasks: Todo CLI Application

**Input**: Design documents from `/specs/001-todo-cli/`
**Prerequisites**: plan.md, spec.md

**Tests**: Tests are optional per spec - implementation focused on functionality

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, `tests/` at repository root
- Paths assume single project structure as defined in plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: src/, src/models/, src/services/, src/cli/, tests/
- [x] T002 Create __init__.py files in all src/ and tests/ directories
- [x] T003 Create pyproject.toml with project metadata and Python 3.13+ requirement

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create custom exception classes in src/exceptions.py (TodoError, TaskNotFoundError, ValidationError)
- [x] T005 Create TaskStatus enum and Task dataclass in src/models/task.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add tasks with title and description

**Independent Test**: Run `todo add "Task title" -d "description"` and verify task is created with unique ID

### Implementation for User Story 1

- [x] T006 [P] [US1] Implement TaskManager.add_task() method in src/services/task_manager.py
- [x] T007 [US1] Implement TaskManager.get_task() method in src/services/task_manager.py
- [x] T008 [US1] Implement TaskManager.get_all_tasks() method in src/services/task_manager.py
- [x] T009 [US1] Create TodoCLI class with _create_parser() in src/cli/main.py
- [x] T010 [US1] Add "add" subcommand to argparse in src/cli/main.py
- [x] T011 [US1] Implement _handle_add() method in src/cli/main.py
- [x] T012 [US1] Implement main() entry point in src/cli/main.py

**Checkpoint**: At this point, users can add tasks via CLI

---

## Phase 4: User Story 2 - View Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to view all tasks with IDs, titles, descriptions, and statuses

**Independent Test**: Add multiple tasks, then run `todo list` to verify all tasks display correctly

### Implementation for User Story 2

- [x] T013 [P] [US2] Add "list" subcommand to argparse in src/cli/main.py
- [x] T014 [US2] Implement _handle_list() method in src/cli/main.py with formatted output

**Checkpoint**: At this point, users can add and view tasks (basic MVP)

---

## Phase 5: User Story 3 - Mark Tasks Complete (Priority: P1) 🎯 MVP

**Goal**: Allow users to toggle task status between complete and incomplete

**Independent Test**: Create task, run `todo complete <id>`, verify status changes when viewing tasks

### Implementation for User Story 3

- [x] T015 [P] [US3] Implement TaskManager.toggle_status() method in src/services/task_manager.py
- [x] T016 [US3] Add "complete" subcommand to argparse in src/cli/main.py
- [x] T017 [US3] Implement _handle_complete() method in src/cli/main.py
- [x] T018 [US3] Add "incomplete" subcommand to argparse in src/cli/main.py
- [x] T019 [US3] Implement _handle_incomplete() method in src/cli/main.py

**Checkpoint**: At this point, MVP is complete - users can add, view, and complete tasks

---

## Phase 6: User Story 4 - Update Tasks (Priority: P2)

**Goal**: Allow users to update task title and/or description

**Independent Test**: Create task, run `todo update <id> -t "new title"`, verify update persists

### Implementation for User Story 4

- [x] T020 [P] [US4] Implement TaskManager.update_task() method in src/services/task_manager.py
- [x] T021 [US4] Add "update" subcommand to argparse in src/cli/main.py
- [x] T022 [US4] Implement _handle_update() method in src/cli/main.py

**Checkpoint**: Users can now update existing tasks

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Allow users to delete tasks by ID

**Independent Test**: Create multiple tasks, run `todo delete <id>`, verify task is removed from list

### Implementation for User Story 5

- [x] T023 [P] [US5] Implement TaskManager.delete_task() method in src/services/task_manager.py
- [x] T024 [US5] Add "delete" subcommand to argparse in src/cli/main.py
- [x] T025 [US5] Implement _handle_delete() method in src/cli/main.py

**Checkpoint**: All CRUD operations are now complete

---

## Phase 8: Error Handling & Validation (Cross-Cutting)

**Purpose**: Ensure robust error handling across all operations

- [x] T026 [P] Add error handling in TodoCLI.run() for TaskNotFoundError and ValidationError
- [x] T027 [P] Add title validation in Task model __post_init__() in src/models/task.py
- [x] T028 Add title validation in TaskManager.add_task() and update_task() methods
- [x] T029 Add TaskNotFoundError raising in TaskManager methods for non-existent IDs
- [x] T030 Add ValidationError raising for empty titles in update operations

**Checkpoint**: Application has robust error handling with clear error messages

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Update CLI help text to be clear and descriptive
- [x] T032 Add status symbols ([x] for complete, [ ] for incomplete) in list output
- [x] T033 Add empty state message when no tasks exist
- [x] T034 Add task count to list output
- [x] T035 Add if __name__ == "__main__" guard to src/cli/main.py
- [x] T036 Verify PEP 8 compliance across all files
- [x] T037 Verify all imports are correct and modules load without errors

**Checkpoint**: Application is complete, tested, and ready for use

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - Can proceed in priority order (P1 → P2)
  - User Story 2 (View) depends on User Story 1 (Add) data
  - User Story 3 (Complete) depends on User Story 1 (Add) data
  - User Stories 4 and 5 (Update, Delete) depend on User Story 1 (Add) data
- **Error Handling (Phase 8)**: Can be done incrementally during user story implementation
- **Polish (Phase 9)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (Add) - P1**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (View) - P1**: Can start after Foundational (Phase 2) - Depends on Add having tasks to display, but view logic is independent
- **User Story 3 (Complete) - P1**: Can start after Foundational (Phase 2) - Depends on Add having tasks to complete
- **User Story 4 (Update) - P2**: Can start after Foundational (Phase 2) - Depends on Add having tasks to update
- **User Story 5 (Delete) - P2**: Can start after Foundational (Phase 2) - Depends on Add having tasks to delete

### Within Each User Story

- Models before services
- Service methods before CLI handlers
- CLI handler implementation before command integration

### Parallel Opportunities

- All Setup tasks can run in parallel
- Foundational tasks (exceptions, model) can run in parallel
- User stories can be implemented in parallel once Foundation is complete (different team members)
- Within US1: Service methods (T006-T008) can run in parallel
- Within US2: Only one task - no parallel opportunity
- Within US3: Service method (T015) and CLI setup (T016-T019) have partial parallelism
- Within US4: Service method (T020) and CLI setup (T021-T022) can run in parallel
- Within US5: Service method (T023) and CLI setup (T024-T025) can run in parallel
- Error handling tasks (T026-T030) can be done in parallel
- Polish tasks (T031-T037) can be done in parallel

---

## Implementation Strategy

### MVP First (User Stories 1, 2, 3 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 - Add Tasks
4. Complete Phase 4: User Story 2 - View Tasks
5. Complete Phase 5: User Story 3 - Mark Complete
6. **STOP and VALIDATE**: Test MVP independently
7. Demo MVP if ready

### Full Implementation

1. Complete MVP (Phases 1-5)
2. Complete Phase 6: User Story 4 - Update Tasks
3. Complete Phase 7: User Story 5 - Delete Tasks
4. Complete Phase 8: Error Handling
5. Complete Phase 9: Polish
6. Full testing of all features

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All code must be generated by Claude Code per constitution
- No manual editing of generated code files
