"""Поиск k-й порядковой статистики без полной сортировки."""

import random


def partition(values, left, right, rng):
    """Разбиение Ломуто с окончательной позицией случайного опорного."""
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, seed=None):
    """Вернуть k-е число по возрастанию, изменяя порядок в списке."""
    if not values:
        raise ValueError("массив пуст")
    if isinstance(k, bool) or not isinstance(k, int) or not 1 <= k <= len(values):
        raise ValueError("номер статистики должен быть целым числом от 1 до длины массива")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    # Цикл не накапливает рекурсивные вызовы при плохих разбиениях.
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]
