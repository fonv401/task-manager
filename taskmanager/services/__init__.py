"""Слой бизнес-логики: операции над списком задач."""

from taskmanager.services.task_service import complete, pending

__all__ = ["pending", "complete"]
