"""Проверки бизнес-логики работы с задачами."""

import unittest

from taskmanager.model.task import Task
from taskmanager.services.task_service import complete, completed, pending


class TaskServiceTests(unittest.TestCase):
    def test_pending(self):
        tasks = [Task(1, "A"), Task(2, "B", True)]
        self.assertEqual([task.id for task in pending(tasks)], [1])

    def test_completed(self):
        tasks = [Task(1, "A"), Task(2, "B", True)]
        self.assertEqual([task.id for task in completed(tasks)], [2])

    def test_pending_empty_list(self):
        self.assertEqual(pending([]), [])
        self.assertEqual(completed([]), [])

    def test_complete(self):
        tasks = [Task(1, "A")]
        self.assertTrue(complete(tasks, 1))
        self.assertTrue(tasks[0].done)
        self.assertFalse(complete(tasks, 999))
