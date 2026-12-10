"""Проверки разбиения Ломуто и порядковой статистики."""

import random
import unittest

from calc.selection import partition, statistic


class StatisticTests(unittest.TestCase):
    def test_instruction_example(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                self.assertEqual(statistic(original[:], k, seed=1), expected)

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_all_ranks(self):
        samples = ([7], [2, 1], [3, 1, 2], [5, -1, 2, 2], [5, 4, 3, 2, 1],
                   [-5, -3, -1, 0, 2], [1, 2, 3, 4, 5], [4, 4, 4, 4], [-100, 100, 0])
        for original in samples:
            expected = sorted(original)
            for seed in (None, 0, 1, 42):
                for k in range(1, len(original) + 1):
                    with self.subTest(values=original, seed=seed, k=k):
                        values = list(original)
                        self.assertEqual(statistic(values, k, seed), expected[k - 1])
                        self.assertEqual(sorted(values), expected)

    def test_invalid_rank(self):
        for k in (0, -1, 4, 1.5, True, False, '1', None):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)

    def test_empty(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_same_seed(self):
        first = [8, 1, 3, 2, 8, 0]
        second = first[:]
        self.assertEqual(statistic(first, 3, seed=7), statistic(second, 3, seed=7))
        self.assertEqual(first, second)

    def test_preserves_global_generator(self):
        state = random.getstate()
        statistic([5, 1, 3, 2], 2, seed=1)
        self.assertEqual(random.getstate(), state)

    def test_equal_values_without_recursion(self):
        # Цикл должен справиться с длинной цепочкой плохих разбиений.
        values = [3] * 1100
        self.assertEqual(statistic(values, 1, seed=1), 3)
        self.assertEqual(values, [3] * 1100)


class PartitionTests(unittest.TestCase):
    def test_partition_properties(self):
        for original in ([7], [3, 1, 2], [2, 2, 2], [5, -1, 2, 2, 0]):
            for seed in (0, 1, 42):
                with self.subTest(values=original, seed=seed):
                    values = list(original)
                    p = partition(values, 0, len(values) - 1, random.Random(seed))
                    self.assertTrue(all(x <= values[p] for x in values[:p]))
                    self.assertTrue(all(x > values[p] for x in values[p + 1:]))
                    self.assertEqual(values[p], sorted(original)[p])
                    self.assertCountEqual(values, original)

    def test_partition_only_changes_selected_part(self):
        values = [100, 4, 1, 3, 2, -100]
        partition(values, 1, 4, random.Random(1))
        self.assertEqual(values[0], 100)
        self.assertEqual(values[-1], -100)
        self.assertCountEqual(values[1:5], [4, 1, 3, 2])
