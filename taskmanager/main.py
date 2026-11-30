"""Точка входа: разбор аргументов командной строки и запуск приложения."""

import argparse

from taskmanager.presentation.formatting import format_task
from taskmanager.services.task_service import pending
from taskmanager.storage.json_storage import load_tasks


def main() -> None:
    """Читает файл с задачами и печатает незавершённые задачи."""
    parser = argparse.ArgumentParser(description="Менеджер задач")
    parser.add_argument("--data", required=True, help="Путь к JSON-файлу")
    args = parser.parse_args()
    tasks = load_tasks(args.data)
    for task in pending(tasks):
        print(format_task(task))


if __name__ == "__main__":
    main()
