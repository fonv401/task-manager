"""Проверки чтения задач из JSON-файла."""

import tempfile
import unittest
from pathlib import Path

from taskmanager.storage.json_storage import load_tasks


class StorageTests(unittest.TestCase):
    def test_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.json"
            path.write_text('[{"id": 1, "title": "Demo", "done": false}]', encoding="utf-8")
            self.assertEqual(load_tasks(str(path))[0].title, "Demo")
