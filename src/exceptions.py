"""Custom exceptions for the todo application."""


class TodoError(Exception):
    """Base exception for todo application errors."""

    pass


class TaskNotFoundError(TodoError):
    """Raised when a task ID does not exist."""

    pass


class ValidationError(TodoError):
    """Raised when input validation fails."""

    pass
