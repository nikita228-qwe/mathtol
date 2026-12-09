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


def before(a, b, descending):
    """Проверить, должно ли a стоять раньше b в выбранном порядке."""
    return out_of_order(b, a, descending)


def quick(values, descending=False):
    """Быстрая сортировка Хоара с ограниченной глубиной рекурсии."""
    quick_part(values, 0, len(values) - 1, descending)


def quick_part(values, left, right, descending):
    """Разбить часть массива и рекурсивно обработать меньшую половину."""
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while before(values[i], pivot, descending):
                i += 1
            while before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1

        # Меньшую часть обрабатываем рекурсией, большую — этим же циклом.
        if j - left < right - i:
            quick_part(values, left, j, descending)
            left = i
        else:
            quick_part(values, i, right, descending)
            right = j


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
}
