"""Слой бизнес-логики: операции над списком задач."""

from taskmanager.services.task_service import complete, completed, pending

__all__ = ["pending", "completed", "complete"]
