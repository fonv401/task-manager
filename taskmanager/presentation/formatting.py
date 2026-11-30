"""Вывод: строковое представление задачи для консоли."""

from taskmanager.model.task import Task


def format_task(task: Task) -> str:
    """Возвращает строку вида ``[ ] 1: Подготовить архитектуру``."""
    mark = "x" if task.done else " "
    return f"[{mark}] {task.id}: {task.title}"
