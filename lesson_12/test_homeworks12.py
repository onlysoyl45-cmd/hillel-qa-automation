"""ДЗ 12.1. Починаємо тестувати

Оберіть від 3 до 5 різних домашніх завдань,
перетворіть їх у функції (якщо це потрібно),
створіть у папці файл homeworks.py, куди вставте ваші функції з ДЗ,
та покрийте їх не менш ніж 10 тестами (це загальна кількість на все ДЗ).
Імпорт та самі тести помістіть в окремому файлі — test_homeworks12.py.

На оцінку впливає як якість тестів, так і розмір тестового покриття.
Мінімум на 10 балів — 1 правильно задизайнений позитивний тест на функцію.
"""

import unittest

from lesson_12.homeworks import Rhombus, calculate_average, reverse_string, sum_numbers


class TestCalculateAverage(unittest.TestCase):
    def test_average_of_positive_numbers(self):
        self.assertEqual(calculate_average([2, 4, 6]), 4)

    def test_average_of_empty_list_is_zero(self):
        self.assertEqual(calculate_average([]), 0.0)

    def test_average_with_fraction(self):
        self.assertAlmostEqual(calculate_average([1, 2]), 1.5)


class TestReverseString(unittest.TestCase):
    def test_reverse_word(self):
        self.assertEqual(reverse_string("Python"), "nohtyP")

    def test_reverse_empty_string(self):
        self.assertEqual(reverse_string(""), "")


class TestRhombus(unittest.TestCase):
    def test_angle_b_is_calculated(self):
        rhombus = Rhombus(side_a=5, angle_a=60)
        self.assertEqual(rhombus.angle_b, 120)

    def test_zero_side_raises_error(self):
        with self.assertRaises(ValueError):
            Rhombus(side_a=0, angle_a=60)

    def test_angle_180_raises_error(self):
        with self.assertRaises(ValueError):
            Rhombus(side_a=5, angle_a=180)


class TestSumNumbers(unittest.TestCase):
    def test_sum_of_numbers(self):
        self.assertEqual(sum_numbers("1,2,3,4"), 10)

    def test_letters_return_message(self):
        self.assertEqual(sum_numbers("qwerty1,2,3"), "Не можу це зробити!")


if __name__ == "__main__":
    unittest.main(verbosity=2)
