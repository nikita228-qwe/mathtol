"""Четыре сортировки, изменяющие переданный список."""

from calc.arrays import MIN_VALUE, MAX_VALUE


def out_of_order(a, b, descending):
    """Определить, нарушают ли два элемента выбранный порядок."""
    if descending:
        return a < b
    return a > b


def bubble(values, descending=False):
    """Сортировка пузырьком с остановкой при отсутствии обменов."""
    n = len(values)
    for i in range(n - 1):
        changed = False
        # После прохода последний элемент неотсортированной части на месте.
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                changed = True
        if not changed:
            break


def selection(values, descending=False):
    """Сортировка выбором лучшего элемента оставшейся части."""
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортировка вставками в уже упорядоченную левую часть."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        # Сдвигаем элементы, освобождая место для текущего числа.
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Сортировка подсчётом числа появлений каждого допустимого значения."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1

    indexes = range(len(counts))
    if descending:
        indexes = range(len(counts) - 1, -1, -1)
    k = 0
    # Восстанавливаем массив из частот в нужном направлении.
    for i in indexes:
        for j in range(counts[i]):
            values[k] = i + MIN_VALUE
            k += 1


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
