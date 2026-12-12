"""ДЗ 12.1. Функції з попередніх домашніх завдань, які покриваємо тестами.

Тести до них — у файлі test_homeworks12.py.
"""


def calculate_average(numbers: list) -> float:
    """Повертає середнє арифметичне списку чисел. (ДЗ 7)"""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def reverse_string(text: str) -> str:
    """Повертає рядок у зворотному порядку. (ДЗ 7)"""
    return text[::-1]


class Rhombus:
    """Ромб з перевірками через __setattr__. (ДЗ 9)"""

    def __init__(self, side_a, angle_a):
        self.side_a = side_a
        self.angle_a = angle_a

    def __setattr__(self, key, value):
        if key == "side_a" and value <= 0:
            raise ValueError("Error: side_a must be greater than 0")
        if key == "angle_a" and (value <= 0 or value >= 180):
            raise ValueError("angle_a must be between 0 and 180")
        if key == "angle_b":
            raise ValueError("angle_b is calculated automatically from angle_a")
        super().__setattr__(key, value)
        if key == "angle_a":
            super().__setattr__("angle_b", 180 - value)


def sum_numbers(line: str):
    """Повертає суму чисел з рядка через кому або повідомлення про помилку. (ДЗ 11)"""
    try:
        total = 0
        for part in line.split(","):
            total += int(part)
        return total
    except ValueError:
        return "Не можу це зробити!"
