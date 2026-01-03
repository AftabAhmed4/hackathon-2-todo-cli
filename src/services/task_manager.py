"""Task management service for the todo application."""

from typing import Dict, List, Optional

from src.exceptions import TaskNotFoundError, ValidationError
from src.models.task import Task, TaskStatus


class TaskManager:
    """Service for managing tasks in memory."""

    def __init__(self):
        """Initialize an empty task manager."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task with the given title and description.

        Args:
            title: Task title (required, non-empty)
            description: Optional task description

        Returns:
            The newly created Task

        Raises:
            ValidationError: If title is empty or whitespace-only
        """
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty")

        task = Task(id=self._next_id, title=title.strip(), description=description.strip(), status=TaskStatus.INCOMPLETE)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID.

        Args:
            task_id: The task ID to retrieve

        Returns:
            The Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks sorted by ID.

        Returns:
            List of all tasks sorted by ID
        """
        return [self._tasks[task_id] for task_id in sorted(self._tasks.keys())]

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """Update task title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task

        Raises:
            TaskNotFoundError: If task with the given ID doesn't exist
            ValidationError: If title is provided but empty or whitespace-only
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        if title is not None:
            if not title or not title.strip():
                raise ValidationError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Raises:
            TaskNotFoundError: If task with the given ID doesn't exist
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        del self._tasks[task_id]

    def toggle_status(self, task_id: int) -> Task:
        """Toggle task status between complete and incomplete.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The Task with updated status

        Raises:
            TaskNotFoundError: If task with the given ID doesn't exist
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        task.status = TaskStatus.COMPLETE if task.status == TaskStatus.INCOMPLETE else TaskStatus.INCOMPLETE
        return task
