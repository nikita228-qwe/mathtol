"""Проверки перемешивания Фишера–Йетса."""

import random
import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertCountEqual(values, original)
        self.assertEqual(len(values), len(original))

    def test_empty(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_one_element(self):
        values = [7]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [7])

    def test_equal_values(self):
        values = [4, 4, 4, 4]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [4, 4, 4, 4])

    def test_same_seed(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        first = original[:]
        second = original[:]
        shuffle(first, seed=42)
        shuffle(second, seed=42)
        self.assertEqual(first, second)

    def test_composition_for_several_seeds(self):
        for original in ([1, 2], [3, 1, 2], [-100, 100, 0, 0, -1]):
            for seed in (None, 0, 1, 42):
                with self.subTest(values=original, seed=seed):
                    values = list(original)
                    self.assertIsNone(shuffle(values, seed))
                    self.assertCountEqual(values, original)
                    self.assertEqual(len(values), len(original))

    def test_preserves_global_generator(self):
        state = random.getstate()
        shuffle([1, 2, 3, 4], seed=1)
        self.assertEqual(random.getstate(), state)
