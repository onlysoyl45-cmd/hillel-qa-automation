"""ДЗ 15.1. Робота з файлами: CSV, JSON, XML.

Дані лежать поруч, у теці ideas_for_test (копія з репозиторію Oleksii).
"""
import csv
import json
import logging
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "ideas_for_test"
SECOND_NAME = "hryhorchuk"

FORMATTER = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")


# Завдання 1. CSV
def read_csv_rows(file_path):
    """Повертає список рядків CSV-файлу; кожен рядок - список значень."""
    rows = []
    with open(file_path, encoding="utf-8", newline="") as file:
        for row in csv.reader(file):
            # Кома в кінці рядка дає зайве порожнє значення, прибираємо його
            while row and row[-1] == "":
                row.pop()
            rows.append(row)
    return rows


def remove_duplicates(first_file, second_file, result_file):
    """Об'єднує два CSV без дублікатів і записує результат у result_file.

    Повертає кількість унікальних рядків даних (без заголовка).
    """
    first_rows = read_csv_rows(first_file)
    second_rows = read_csv_rows(second_file)
    header = first_rows[0]

    unique_rows = []
    for row in first_rows[1:] + second_rows[1:]:
        if row not in unique_rows:
            unique_rows.append(row)

    with open(result_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(unique_rows)
    return len(unique_rows)


# Завдання 2. JSON
json_logger = logging.getLogger("json_validator")
json_logger.setLevel(logging.ERROR)
json_logger.propagate = False


def validate_json_files(folder, log_file):
    """Перевіряє всі *.json у теці folder, помилки пише в log_file.

    Повертає список імен невалідних файлів.
    """
    handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
    handler.setFormatter(FORMATTER)
    json_logger.addHandler(handler)

    invalid_files = []
    for path in sorted(Path(folder).glob("*.json")):
        try:
            with open(path, encoding="utf-8") as file:
                json.load(file)
        except json.JSONDecodeError as error:
            json_logger.error(f"{path.name} - невалідний JSON: {error}")
            invalid_files.append(path.name)

    json_logger.removeHandler(handler)
    handler.close()
    return invalid_files


# Завдання 3. XML
xml_logger = logging.getLogger("xml_search")
xml_logger.setLevel(logging.INFO)
xml_logger.propagate = False
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(FORMATTER)
xml_logger.addHandler(console_handler)


def find_incoming(xml_file, group_number):
    """Повертає текст timingExbytes/incoming для групи з номером group_number.

    Якщо групи немає або в неї немає timingExbytes - повертає None.
    """
    root = ET.parse(xml_file).getroot()
    for group in root.findall("group"):
        if group.findtext("number") == str(group_number):
            incoming = group.findtext("timingExbytes/incoming")
            xml_logger.info(f"Група {group_number}: incoming = {incoming}")
            return incoming

    xml_logger.info(f"Групу {group_number} не знайдено")
    return None


if __name__ == "__main__":
    csv_dir = DATA_DIR / "work_with_csv"
    remove_duplicates(csv_dir / "random-michaels.csv", csv_dir / "random.csv",
                      BASE_DIR / f"result_{SECOND_NAME}.csv")
    validate_json_files(DATA_DIR / "work_with_json", BASE_DIR / f"json__{SECOND_NAME}.log")
    for number in range(6):
        find_incoming(DATA_DIR / "work_with_xml" / "groups.xml", number)
