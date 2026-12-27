"""Тести до ДЗ 15.1. Запуск: правою кнопкою всередині файлу, Run."""
import tempfile
import unittest
from pathlib import Path

from lesson_15 import homework_15 as hw

CSV_DIR = hw.DATA_DIR / "work_with_csv"
JSON_DIR = hw.DATA_DIR / "work_with_json"
XML_FILE = hw.DATA_DIR / "work_with_xml" / "groups.xml"


class TestRemoveDuplicates(unittest.TestCase):
    def setUp(self):
        # Тимчасова тека: тести не чіпають справжній файл результату
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.result_file = Path(folder.name) / "result.csv"
        self.count = hw.remove_duplicates(
            CSV_DIR / "random-michaels.csv", CSV_DIR / "random.csv", self.result_file)
        self.rows = hw.read_csv_rows(self.result_file)

    def test_unique_rows_count(self):
        self.assertEqual(self.count, 101)
        self.assertEqual(len(self.rows), 102)       # 101 рядок даних і заголовок

    def test_result_has_no_duplicates(self):
        unique = {tuple(row) for row in self.rows}
        self.assertEqual(len(self.rows), len(unique))

    def test_no_rows_are_lost(self):
        for name in ["random-michaels.csv", "random.csv"]:
            for row in hw.read_csv_rows(CSV_DIR / name):
                self.assertIn(row, self.rows)


class TestValidateJson(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.log_file = Path(folder.name) / "json.log"
        self.invalid_files = hw.validate_json_files(JSON_DIR, self.log_file)

    def test_only_login_json_is_invalid(self):
        self.assertEqual(self.invalid_files, ["login.json"])

    def test_error_is_written_to_log(self):
        lines = self.log_file.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 1)
        self.assertIn("ERROR", lines[0])
        self.assertIn("login.json", lines[0])


class TestFindIncoming(unittest.TestCase):
    def test_existing_group(self):
        self.assertEqual(hw.find_incoming(XML_FILE, 0), "0xQUIN")
        self.assertEqual(hw.find_incoming(XML_FILE, 2), "0xACDC")

    def test_group_without_timing(self):
        self.assertIsNone(hw.find_incoming(XML_FILE, 1))

    def test_missing_group(self):
        self.assertIsNone(hw.find_incoming(XML_FILE, 3))

    def test_result_is_logged(self):
        with self.assertLogs("xml_search", level="INFO") as logs:
            hw.find_incoming(XML_FILE, 2)
        self.assertEqual(logs.records[0].levelname, "INFO")
        self.assertIn("0xACDC", logs.output[0])


if __name__ == "__main__":
    unittest.main()
