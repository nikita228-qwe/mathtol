"""Проверки двоичного поиска без требования конкретного индекса повторов."""

import unittest

from calc.arrays import binary_search


class SearchTests(unittest.TestCase):
    def test_found_values(self):
        values = [-100, -2, 0, 5, 100]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_first_index_is_valid(self):
        self.assertEqual(binary_search([1, 3, 5], 1), 0)

    def test_duplicates(self):
        values = [1, 2, 2, 2, 5]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_absent_values(self):
        for target in (-101, 2, 101):
            with self.subTest(target=target):
                self.assertIsNone(binary_search([-100, 0, 100], target))

    def test_empty(self):
        self.assertIsNone(binary_search([], 1))

    def test_one_element(self):
        self.assertEqual(binary_search([7], 7), 0)
        self.assertIsNone(binary_search([7], 8))
