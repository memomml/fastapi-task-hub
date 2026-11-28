"""In-memory Task & Project Management API service."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional
import uuid


class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


@dataclass
class TaskItem:
    title: str
    priority: int = 2
    status: TaskStatus = TaskStatus.TODO
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class TaskStore:
    """Thread-safe style in-memory task repository with filtering."""

    def __init__(self) -> None:
        self._tasks: dict[str, TaskItem] = {}

    def create(self, title: str, priority: int = 2) -> TaskItem:
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        if priority not in {1, 2, 3}:
            raise ValueError("Priority must be 1 (high), 2 (medium), or 3 (low).")
        item = TaskItem(title=title.strip(), priority=priority)
        self._tasks[item.id] = item
        return item

    def get(self, task_id: str) -> Optional[TaskItem]:
        return self._tasks.get(task_id)

    def list_all(self, status: Optional[TaskStatus] = None) -> list[TaskItem]:
        items = list(self._tasks.values())
        if status is not None:
            items = [t for t in items if t.status == status]
        return sorted(items, key=lambda t: t.priority)

    def update_status(self, task_id: str, status: TaskStatus) -> TaskItem:
        item = self._tasks.get(task_id)
        if item is None:
            raise KeyError(f"Task '{task_id}' not found.")
        item.status = status
        return item

    def delete(self, task_id: str) -> bool:
        return self._tasks.pop(task_id, None) is not None
