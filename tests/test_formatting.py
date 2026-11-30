"""Проверки строкового представления задачи."""

import unittest

from taskmanager.model.task import Task
from taskmanager.presentation.formatting import format_task


class FormattingTests(unittest.TestCase):
    def test_format(self):
        self.assertEqual(format_task(Task(1, "Demo")), "[ ] 1: Demo")
