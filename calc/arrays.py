"""Генерация, проверка и поиск в списке целых чисел."""

import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def check_count(count):
    """Проверить количество элементов."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def validate(values):
    """Проверить размер массива и диапазон его элементов."""
    check_count(len(values))
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"элемент вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создать список случайных целых чисел с включёнными границами."""
    check_count(count)
    if not MIN_VALUE <= low <= high <= MAX_VALUE:
        raise ValueError(
            f"границы должны удовлетворять {MIN_VALUE} <= min <= max <= {MAX_VALUE}"
        )
    random.seed(seed)
    values = []
    for i in range(count):
        values.append(random.randint(low, high))
    return values


def check_order(values):
    """Проверить порядок по возрастанию, разрешая равные элементы."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")


def binary_search(values, value):
    """Вернуть индекс найденного элемента с нуля либо None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == value:
            return middle
        # Продолжаем поиск только в подходящей половине массива.
        if values[middle] < value:
            left = middle + 1
        else:
            right = middle - 1
    return None


def shuffle(values, seed=None):
    """Перемешать список на месте алгоритмом Фишера–Йетса."""
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
