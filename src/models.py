"""
Data models for the Todo application.
"""
from dataclasses import dataclass
from enum import Enum

class Status(Enum):
    """Task status enumeration."""
    PENDING = "pending"
    COMPLETED = "completed"

@dataclass
class Task:
    """Represents a single todo task."""
    id: int
    title: str
    description: str = ""
    status: Status = Status.PENDING
