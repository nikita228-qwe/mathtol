"""Точка входа mathtool, получение данных и вывод результатов."""

import sys
import time

from calc import arrays, equation, integration, selection, series, sorting, stats
from cli import build_parser


def handle_solve(args):
    """Получить коэффициенты, решить уравнение и напечатать ответ."""
    a, b, c = args.a, args.b, args.c
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except (ValueError, EOFError):
            raise ValueError("коэффициент не является целым числом")
    elif None in (a, b, c):
        raise ValueError("укажите все три коэффициента либо ни одного")

    equation_type, d, roots = equation.solve(a, b, c)
    print(f"Уравнение {equation_type}")
    if d is not None:
        print(f"Дискриминант: {d}")
    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif roots:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")
    return 0


def read_numbers(lines):
    """Прочитать вещественные числа из строк файла или стандартного ввода."""
    numbers = []
    for line in lines:
        for word in line.split():
            try:
                numbers.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом")
            if len(numbers) > stats.MAX_COUNT:
                raise ValueError(f"чисел больше {stats.MAX_COUNT}")
    return numbers


def handle_stats(args):
    """Прочитать последовательность и напечатать все показатели."""
    if args.input is None:
        numbers = read_numbers(sys.stdin)
    else:
        try:
            with open(args.input, encoding="utf-8-sig") as lines:
                numbers = read_numbers(lines)
        except OSError:
            raise OSError("файл не открывается")

    stats.validate(numbers)
    for name, func, fmt in stats.REPORT:
        number = func(numbers)
        if number is None:
            answer = "НЕ СУЩЕСТВУЕТ"
        else:
            answer = format(number, fmt)
        print(f"{name}: {answer}")
    return 0


def handle_series(args):
    """Просуммировать выбранный ряд и напечатать число слагаемых."""
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        count = args.terms
        result = series.sum_by_terms(term, count)
    else:
        result, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.4f}")
    return 0


def handle_integrate(args):
    """Проверить пределы, вычислить интеграл и напечатать результат."""
    func, formula, low, high, with_ends = integration.FUNCTIONS[args.func]
    integration.validate_limits(args.start, args.end, low, high, with_ends)
    result = integration.integrate(func, args.start, args.end, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


def read_array(path):
    """Прочитать целые числа из файла либо до пустой строки или EOF."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as file:
            text = file.read()
    else:
        print("Введите числа. Пустая строка завершает ввод:", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        text = " ".join(lines)

    words = text.replace(",", " ").split()
    try:
        values = [int(word) for word in words]
    except ValueError:
        raise ValueError("элемент массива не является целым числом")
    arrays.validate(values)
    return values


def write_array(values, path):
    """Напечатать массив либо записать одну строку в файл UTF-8."""
    text = " ".join(str(value) for value in values) + "\n"
    if path is None:
        print(text, end="")
    else:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        print(f"Записано элементов: {len(values)} в файл {path}")


def measure(name, operation, parameters):
    """Измерить только расчётную операцию и вернуть её результат."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_fill(args):
    """Создать случайный массив и вывести или сохранить его."""
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0


def handle_sort(args):
    """Прочитать массив, отсортировать выбранным методом и вывести."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, [values, descending])
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Проверить порядок и найти число двоичным поиском."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"модуль искомого числа больше {arrays.MAX_SEARCH}")
    values = read_array(args.input)
    arrays.check_order(values)
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.", file=sys.stderr)
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    """Прочитать массив и вывести значение порядковой статистики."""
    values = read_array(args.input)
    result = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {result}")
    return 0


def handle_shuffle(args):
    """Прочитать массив, перемешать и вывести либо сохранить его."""
    values = read_array(args.input)
    arrays.shuffle(values, args.seed)
    write_array(values, args.output)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    try:
        sys.exit(HANDLERS[args.command](args))
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        sys.exit(1)
