"""
Core logic for managing todo tasks.
"""
from typing import List, Optional
from models import Task, Status

class TodoManager:
    """Manages a collection of tasks."""

    def __init__(self):
        self.tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task."""
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")

        task = Task(id=self._next_id, title=title.strip(), description=description.strip())
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks."""
        return self.tasks

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """Update an existing task."""
        task = self._find_task(task_id)
        if title is not None:
            if not title.strip():
                raise ValueError("Updated title cannot be empty.")
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by ID."""
        task = self._find_task(task_id)
        self.tasks.remove(task)

    def toggle_status(self, task_id: int) -> Task:
        """Toggle task status between pending and completed."""
        task = self._find_task(task_id)
        if task.status == Status.PENDING:
            task.status = Status.COMPLETED
        else:
            task.status = Status.PENDING
        return task

    def _find_task(self, task_id: int) -> Task:
        """Helper to find a task by ID or raise ValueError."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found.")
