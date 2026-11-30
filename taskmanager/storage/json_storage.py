"""Хранение данных: чтение списка задач из JSON-файла."""

import json
from pathlib import Path

from taskmanager.model.task import Task


def load_tasks(path: str) -> list[Task]:
    """Загружает задачи из JSON-файла и возвращает список объектов ``Task``."""
    records = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Task(**record) for record in records]
