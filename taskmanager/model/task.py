"""Модель данных: описание одной задачи."""

from dataclasses import dataclass


@dataclass
class Task:
    """Задача хранится в списке задач и имеет три поля."""

    id: int
    title: str
    done: bool = False
