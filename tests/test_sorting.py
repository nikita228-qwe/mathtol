"""Проверки всех семи сортировок в обоих направлениях."""

import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    def test_all_methods_both_directions(self):
        samples = ([], [7], [2, 1], [3, 1, 2], [4, 1, 3, 2], [5, 4, 3, 2, 1],
                   [1, 2, 3, 4, 5], [2, 1, 2, 0, 1], [3, 3, 3], [-100, 100, 0, -1])
        for name, method in METHODS.items():
            for descending in (False, True):
                for original in samples:
                    with self.subTest(method=name, descending=descending, values=original):
                        values = list(original)
                        result = method(values, descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))

    def test_default_is_ascending(self):
        for name, method in METHODS.items():
            with self.subTest(method=name):
                values = [3, -1, 2, 2]
                self.assertIsNone(method(values))
                self.assertEqual(values, [-1, 2, 2, 3])
