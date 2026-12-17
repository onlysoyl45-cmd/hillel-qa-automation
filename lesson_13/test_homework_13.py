"""
ДЗ 13.1. Тестування логеру.

Набір тестів для функції log_event з файлу homework_13.py.

Запуск із кореня репозиторію:
    python -m unittest lesson_13.test_homework_13 -v
"""

import unittest

from lesson_13.homework_13 import log_event


class TestLogEvent(unittest.TestCase):
    """Тести рівня і тексту повідомлення про вхід у систему."""

    def test_success_is_logged_as_info(self):
        with self.assertLogs("log_event", level="INFO") as captured:
            log_event("andrii", "success")

        self.assertEqual(captured.records[0].levelname, "INFO")

    def test_expired_is_logged_as_warning(self):
        with self.assertLogs("log_event", level="INFO") as captured:
            log_event("andrii", "expired")

        self.assertEqual(captured.records[0].levelname, "WARNING")

    def test_failed_is_logged_as_error(self):
        with self.assertLogs("log_event", level="INFO") as captured:
            log_event("andrii", "failed")

        self.assertEqual(captured.records[0].levelname, "ERROR")

    def test_unknown_status_is_logged_as_error(self):
        with self.assertLogs("log_event", level="INFO") as captured:
            log_event("andrii", "qwerty")

        self.assertEqual(captured.records[0].levelname, "ERROR")

    def test_message_contains_username_and_status(self):
        with self.assertLogs("log_event", level="INFO") as captured:
            log_event("andrii", "success")

        self.assertEqual(
            captured.records[0].getMessage(),
            "Login event - Username: andrii, Status: success",
        )

    def test_one_call_writes_one_message(self):
        with self.assertLogs("log_event", level="INFO") as captured:
            log_event("andrii", "success")

        self.assertEqual(len(captured.records), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
