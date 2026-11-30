"""Бизнес-логика: выборка и изменение задач."""

from taskmanager.model.task import Task


def pending(tasks: list[Task]) -> list[Task]:
    """Возвращает задачи, которые ещё не выполнены."""
    return [task for task in tasks if not task.done]


def completed(tasks: list[Task]) -> list[Task]:
    """Возвращает задачи, которые уже выполнены."""
    return [task for task in tasks if task.done]


def complete(tasks: list[Task], task_id: int) -> bool:
    """Отмечает задачу выполненной.

    Возвращает ``True``, если задача найдена и переведена в состояние
    «выполнено», и ``False``, если задачи с таким идентификатором нет.
    """
    for task in tasks:
        if task.id == task_id:
            task.done = True
            return True
    return False
