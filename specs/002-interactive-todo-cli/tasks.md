# Tasks: Interactive Todo CLI Application

**Input**: Interactive menu-based CLI requirements
**Prerequisites**: Python 3.13+, in-memory storage, modular structure

**Tests**: Manual testing via interactive menu execution

**Organization**: Tasks grouped by menu option/functionality to enable independent implementation.

## Format: `[ID] [P?] [Function] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Function]**: Which menu function this task belongs to
- Include exact file paths and function names in descriptions

## Path Conventions

- Single project: repository root with `main.py`, `todo.py`, `models.py`
- Modular structure: 3 files as specified

---

## Phase 1: Setup & Foundation

**Purpose**: Project initialization and base structure

- [X] T001 Create project structure with three main files: `main.py`, `todo.py`, `models.py`
- [X] T002 [P] Create `models.py` with Task dataclass and Status enum
- [X] T003 [P] Create `todo.py` with TodoManager class skeleton
- [X] T004 Create `main.py` with main() function entry point
- [X] T005 Add module docstrings and type hints to all files

**Checkpoint**: Project structure ready, core classes defined

---

## Phase 2: Menu System - Main Menu Display (Function: display_menu)

**Goal**: Display interactive menu with numbered options and emojis

**Independent Test**: Run application and verify menu displays with all 6 options

### Implementation Tasks

- [X] T006 [P] Implement `display_menu()` function in `main.py` to show menu with emojis
- [X] T007 Add menu options: 1️⃣ Add Task, 2️⃣ Update Task, 3️⃣ View Tasks, 4️⃣ Delete Task, 5️⃣ Mark Complete/Incomplete, ❌ Exit
- [X] T008 Format menu with clear spacing and visual separators
- [X] T009 Add menu title "📋 Todo List Manager" at top

**Checkpoint**: Menu displays with all options and emojis

---

## Phase 3: Menu System - User Input (Function: get_user_choice)

**Goal**: Get and validate user's menu selection

**Independent Test**: Enter various inputs (1-6, invalid, text) and verify validation

### Implementation Tasks

- [X] T010 [P] Implement `get_user_choice()` function in `main.py`
- [X] T011 Add input validation: only accept 1-6 integers
- [X] T012 Display error message for invalid input with clear instruction
- [X] T013 Loop until valid input received

**Checkpoint**: User can only select valid menu options

---

## Phase 4: Core Function - Add Task (Function: add_task)

**Goal**: Add tasks with title, description, and unique ID

**Independent Test**: Select option 1, enter title + description, verify task appears in view

### Data Model Tasks

- [ ] T014 [P] Define Task dataclass in `models.py` with fields:
  - `id: int` (unique sequential)
  - `title: str` (required, non-empty)
  - `description: str` (optional, default "")
  - `status: Status` (enum, default "pending")

- [ ] T015 [P] Define Status enum in `models.py` with values: "pending", "completed"

### Service Layer Tasks

- [X] T016 Implement `add_task(title: str, description: str)` method in `todo.py` (TodoManager class)
- [X] T017 Add title validation: raise ValueError if title is empty or whitespace
- [X] T018 Implement auto-increment ID counter starting from 1
- [X] T019 Store task in in-memory list (O(1) append)

### CLI Integration Tasks

- [X] T020 Implement `add_task()` handler function in `main.py`
- [X] T021 Prompt user for title with input(): "Enter task title: "
- [X] T022 Prompt user for description with input(): "Enter description (press Enter to skip): "
- [X] T023 Call TodoManager.add_task() with user input
- [X] T024 Display success message with assigned task ID: "✅ Task #<id> added!"
- [X] T025 Handle ValueError from empty title with user-friendly message

**Checkpoint**: Users can add tasks via menu option 1

---

## Phase 5: Core Function - View Tasks (Function: view_tasks)

**Goal**: Display all tasks with ID, title, status

**Independent Test**: Add multiple tasks, select option 3, verify all display with status icons

### Service Layer Tasks

- [X] T026 [P] Implement `get_all_tasks() -> List[Task]` method in `todo.py`
- [X] T027 Return tasks sorted by ID (already sequential)

### CLI Integration Tasks

- [ ] T028 [P] Implement `view_tasks()` handler function in `main.py`
- [ ] T029 Check if task list is empty, display "📭 No tasks found!" if true
- [ ] T030 Display task count header: "📊 Total Tasks: <count>"
- [ ] T031 Loop through tasks and format each with:
  - ID (e.g., "Task #1:")
  - Status icon: ✅ for "completed", ⏳ for "pending"
  - Title
  - Description (if not empty)
- [ ] T032 Add visual separator between tasks (e.g., "---")

**Checkpoint**: Users can view all tasks with status indicators

---

## Phase 6: Core Function - Update Task (Function: update_task)

**Goal**: Update task title and/or description by ID

**Independent Test**: Add task, select option 2, enter ID + new title, verify update persists

### Service Layer Tasks

- [X] T033 [P] Implement `update_task(task_id: int, title: str = None, description: str = None)` in `todo.py`
- [X] T034 Validate task exists by ID, raise ValueError if not found
- [X] T035 Update title if provided (not None), validate non-empty
- [X] T036 Update description if provided (can be empty string)
- [X] T037 Return updated Task

### CLI Integration Tasks

- [X] T038 [P] Implement `update_task()` handler function in `main.py`
- [X] T039 Prompt user for task ID: "Enter task ID to update: "
- [X] T040 Validate task exists, display error if not found
- [X] T041 Prompt for new title: "Enter new title (press Enter to keep current): "
- [X] T042 Prompt for new description: "Enter new description (press Enter to keep current): "
- [X] T043 Call TodoManager.update_task() with inputs
- [X] T044 Display success message: "✅ Task #<id> updated!"

**Checkpoint**: Users can update task details via menu option 2

---

## Phase 7: Core Function - Delete Task (Function: delete_task)

**Goal**: Delete task by ID with confirmation

**Independent Test**: Add tasks, select option 4, enter ID + confirm, verify task removed

### Service Layer Tasks

- [X] T045 [P] Implement `delete_task(task_id: int)` method in `todo.py`
- [X] T046 Validate task exists, raise ValueError if not
- [X] T047 Remove task from list by ID

### CLI Integration Tasks

- [X] T048 [P] Implement `delete_task()` handler function in `main.py`
- [X] T049 Prompt user for task ID: "Enter task ID to delete: "
- [X] T050 Find and display task details before deletion
- [X] T051 Prompt for confirmation: "❓ Are you sure? (y/n): "
- [X] T052 Process deletion if user confirms ('y' or 'Y')
- [X] T053 Display success message: "🗑️  Task #<id> deleted!"
- [X] T054 Display cancellation message if user declines: "❌ Deletion cancelled"

**Checkpoint**: Users can delete tasks with confirmation via menu option 4

---

## Phase 8: Core Function - Mark Complete/Incomplete (Function: toggle_status)

**Goal**: Toggle task status between pending and completed

**Independent Test**: Add task, select option 5, enter ID, verify status changes

### Service Layer Tasks

- [X] T055 [P] Implement `toggle_status(task_id: int)` method in `todo.py`
- [X] T056 Validate task exists, raise ValueError if not
- [X] T057 Toggle status: "pending" ↔ "completed"
- [X] T058 Return updated Task with new status

### CLI Integration Tasks

- [ ] T059 [P] Implement `toggle_status()` handler function in `main.py`
- [ ] T060 Prompt user for task ID: "Enter task ID to mark: "
- [ ] T061 Validate task exists, display error if not
- [ ] T062 Call TodoManager.toggle_status() with input ID
- [ ] T063 Display status-appropriate message:
  - If now "completed": "✅ Task #<id> marked as completed!"
  - If now "pending": "⏳ Task #<id> marked as pending!"

**Checkpoint**: Users can toggle task status via menu option 5

---

## Phase 9: Menu System - Exit Handler (Function: exit_app)

**Goal**: Gracefully exit the application

**Independent Test**: Select option 6, verify app exits cleanly

### Implementation Tasks

- [X] T064 [P] Implement `exit_app()` handler function in `main.py`
- [X] T065 Display farewell message: "👋 Goodbye! Thanks for using Todo List Manager."
- [X] T066 Return exit signal or call sys.exit(0)

**Checkpoint**: Application exits cleanly with goodbye message

---

## Phase 10: Main Application Loop (Function: main_loop)

**Goal**: Coordinate menu display, user input, and function routing

**Independent Test**: Run app, navigate all menu options, verify loop continues until exit

### Implementation Tasks

- [X] T067 Implement `main_loop()` function in `main.py`
- [X] T068 Create infinite while loop with condition to continue running
- [X] T069 Call `display_menu()` at start of each iteration
- [X] T070 Call `get_user_choice()` to get user selection
- [X] T071 Implement function router with match/case or if/elif:
  - 1 → add_task()
  - 2 → update_task()
  - 3 → view_tasks()
  - 4 → delete_task()
  - 5 → toggle_status()
  - 6 → exit_app() and break loop
- [X] T072 Add pause after each operation (except exit): input("\nPress Enter to continue...")
- [X] T073 Clear screen between menu displays (optional, platform-dependent)

**Checkpoint**: Full menu system functional with all options working

---

## Phase 11: Entry Point Integration (Function: main)

**Goal**: Wire up application initialization and execution

**Independent Test**: Run `python main.py`, verify app starts and runs menu

### Implementation Tasks

- [X] T074 Implement `main()` function in `main.py`
- [X] T075 Initialize TodoManager instance: `todo_manager = TodoManager()`
- [X] T076 Display welcome message: "🎉 Welcome to Todo List Manager!"
- [X] T077 Call `main_loop()` to start interactive session
- [X] T078 Add if `__name__ == "__main__"` guard
- [X] T079 Call `main()` inside guard

**Checkpoint**: Application runs from command line with `python main.py`

---

## Phase 12: Error Handling & Polish (Cross-Cutting)

**Purpose**: Robust error handling and user experience improvements

### Error Handling Tasks

- [X] T080 [P] Add try/except in all handler functions
- [X] T081 Catch ValueError for validation errors (empty title, invalid ID)
- [X] T082 Catch IndexError for list access errors
- [X] T083 Display user-friendly error messages for all exceptions
- [X] T084 Log errors to stderr (optional, can use print with file=sys.stderr)

### User Experience Tasks

- [X] T085 Add consistent spacing and formatting throughout
- [X] T086 Ensure all status icons match requirements (✅ completed, ⏳ pending)
- [X] T087 Add empty input handling (defaults/skips as appropriate)
- [X] T088 Add title/ID trim and validation before operations
- [X] T089 Verify all prompts end with ": " and have clear instructions

### Code Quality Tasks

- [X] T090 Add type hints to all functions
- [X] T091 Add docstrings to all functions following PEP 257
- [X] T092 Follow PEP 8 naming conventions (snake_case)
- [X] T093 Add module-level docstrings
- [X] T094 Verify all imports are at top of files

**Checkpoint**: Application has robust error handling and polished UX

---

## Phase 13: Testing & Validation

**Purpose**: Comprehensive testing of all functionality

### Manual Test Checklist

- [ ] T095 Test menu display - verify all options show correctly
- [ ] T096 Test adding task - verify ID assignment and storage
- [ ] T097 Test adding multiple tasks - verify sequential IDs
- [ ] T098 Test viewing tasks - verify formatting and status icons
- [ ] T099 Test updating task title - verify persistence
- [ ] T100 Test updating task description - verify persistence
- [ ] T101 Test updating both title and description
- [ ] T102 Test deleting task with confirmation - verify removal
- [ ] T103 Test deleting task with cancellation - verify no deletion
- [ ] T104 Test toggling status from pending to completed
- [ ] T105 Test toggling status from completed to pending
- [ ] T106 Test invalid task ID in all operations (update, delete, toggle)
- [ ] T107 Test empty title in add and update operations
- [ ] T108 Test viewing empty task list
- [ ] T109 Test invalid menu options (letters, numbers > 6, 0)
- [ ] T110 Test exit function - verify clean exit

### Integration Tests

- [ ] T111 Run complete workflow: add 3 tasks, update one, complete one, delete one
- [ ] T112 Test app restart - verify in-memory storage resets (as expected)
- [ ] T113 Verify all PEP 8 compliance with linter (optional)

**Checkpoint**: All functionality tested and working correctly

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1**: No dependencies - foundation only
- **Phases 2-3**: Can proceed in parallel (menu system)
- **Phases 4-9**: All depend on Phase 1 (models + TodoManager base)
  - Can implement all core functions in parallel
- **Phase 10**: Depends on all core functions (Phases 4-9)
- **Phase 11**: Depends on Phase 10 (main loop)
- **Phase 12**: Can be done incrementally during implementation
- **Phase 13**: Depends on all implementation phases

### Function Dependencies

- **All core functions** (add, view, update, delete, toggle) depend on:
  - Task model (Phase 4)
  - TodoManager methods (Phase 4-8)

- **Main loop** (Phase 10) depends on:
  - display_menu (Phase 2)
  - get_user_choice (Phase 3)
  - All handler functions (Phases 4-9)

### Parallel Opportunities

- **Phase 2 & 3**: Menu system can be developed in parallel
- **Phase 4-8**: All core functions can be developed in parallel (different developers)
- **Within Phase 4**: Data model (T014-T015), service (T016-T019), CLI (T020-T025) can run in parallel
- **Within each core function phase**: Service layer and CLI integration can be parallel
- **Phase 12**: Error handling and UX tasks can be done in parallel

---

## Implementation Strategy

### Incremental by Function

1. **Foundation** (Phase 1): Setup all files and base structures
2. **Menu System** (Phases 2-3): Display and input handling
3. **Add Task** (Phase 4): Implement add functionality and test
4. **View Tasks** (Phase 5): Implement view functionality and test
5. **Update Task** (Phase 6): Implement update functionality and test
6. **Toggle Status** (Phase 8): Implement toggle and test
7. **Delete Task** (Phase 7): Implement delete and test
8. **Main Loop** (Phase 10): Wire up all functions
9. **Entry Point** (Phase 11): Make app runnable
10. **Polish & Test** (Phases 12-13): Refine and validate

### MVP First

1. Complete Phases 1-3 (Foundation + Menu)
2. Complete Phase 4 (Add Task)
3. Complete Phase 5 (View Tasks)
4. **STOP and TEST**: Basic add + view works
5. Continue with remaining features

### Full Implementation

1. Complete all phases sequentially
2. Comprehensive testing in Phase 13
3. Refinement in Phase 12 (can be done incrementally)

---

## Notes

- **Storage**: In-memory list/dict only - data lost on exit (by design)
- **IDs**: Sequential, start from 1, gaps on deletion
- **Validation**: Title must be non-empty, ID must exist for update/delete/toggle
- **Error Messages**: User-friendly, clear, actionable
- **Emojis**: Use exactly as specified (1️⃣, 2️⃣, 3️⃣, 4️⃣, 5️⃣, ❌, ✅, ⏳, 📋, 📊, 📭)
- **Modularity**: 3 files as specified (main.py, todo.py, models.py)
- **No Manual Coding**: All code generated via Claude Code
- **Python Version**: 3.13+ with type hints and modern syntax

---

## Function Mapping Summary

| Menu Option | Handler Function | Service Method | Status Icon |
|------------|-----------------|-----------------|-------------|
| 1️⃣ Add Task | `add_task()` in main.py | `TodoManager.add_task()` | - |
| 2️⃣ Update Task | `update_task()` in main.py | `TodoManager.update_task()` | - |
| 3️⃣ View Tasks | `view_tasks()` in main.py | `TodoManager.get_all_tasks()` | ✅ / ⏳ |
| 4️⃣ Delete Task | `delete_task()` in main.py | `TodoManager.delete_task()` | - |
| 5️⃣ Mark Complete/Incomplete | `toggle_status()` in main.py | `TodoManager.toggle_status()` | ✅ / ⏳ |
| ❌ Exit | `exit_app()` in main.py | N/A | - |
