"""Описание команд и параметров mathtool."""

import argparse

from calc import arrays, equation, integration, series, sorting, stats


def build_parser():
    """Создать разборщик с общей справкой и справкой каждой команды."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями и числовыми последовательностями.",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser(
        "solve", help="решить линейное или квадратное уравнение",
        description="Укажите все три коэффициента либо введите их с клавиатуры.",
        allow_abbrev=False,
    )
    for name in "abc":
        solve.add_argument(
            f"-{name}", type=int,
            help=f"целый коэффициент {name.upper()} по модулю до {equation.MAX_VALUE}",
        )

    stats_parser = commands.add_parser(
        "stats", help="вычислить показатели последовательности",
        description=f"Статистика по последовательности из 1–{stats.MAX_COUNT} чисел.",
        allow_abbrev=False,
    )
    stats_parser.add_argument("--input", help="файл с числами, по умолчанию стандартный ввод")

    series_parser = commands.add_parser(
        "series", help="просуммировать знакочередующийся ряд",
        description="Сложить ряд по количеству слагаемых или по точности.",
        allow_abbrev=False,
    )
    series_parser.add_argument("--func", choices=sorted(series.FORMULAS), required=True,
                           help="имя ряда")
    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int,
                      help=f"количество слагаемых от 1 до {series.MAX_TERMS}")
    group.add_argument("--eps", type=float, help=f"точность, 0 < eps <= {series.MAX_EPS}")

    integrate_parser = commands.add_parser(
        "integrate", help="вычислить интеграл методом левых прямоугольников",
        description="Интеграл на заданном отрезке.",
        allow_abbrev=False,
    )
    integrate_parser.add_argument("--func", choices=sorted(integration.FUNCTIONS), required=True,
                          help="функция: ratio на [0; 20], root на (-5; 5)")
    integrate_parser.add_argument("--from", dest="start", type=float, required=True,
                          help="нижний предел интегрирования")
    integrate_parser.add_argument("--to", dest="end", type=float, required=True,
                          help="верхний предел интегрирования")
    integrate_parser.add_argument("--steps", type=int, required=True,
                          help=f"количество шагов от 1 до {integration.MAX_STEPS}")
    fill_parser = commands.add_parser(
        "fill", help="создать массив случайных целых чисел", allow_abbrev=False,
    )
    fill_parser.add_argument("-c", "--count", type=int, required=True,
                            help=f"количество элементов от 1 до {arrays.MAX_COUNT}")
    fill_parser.add_argument("--min", type=int, default=arrays.MIN_VALUE,
                            help=f"нижняя граница, по умолчанию {arrays.MIN_VALUE}")
    fill_parser.add_argument("--max", type=int, default=arrays.MAX_VALUE,
                            help=f"верхняя граница, по умолчанию {arrays.MAX_VALUE}")
    fill_parser.add_argument("--seed", type=int, help="начальное значение генератора")
    fill_parser.add_argument("-o", "--output", help="файл для созданного массива")

    sort_parser = commands.add_parser(
        "sort", help="отсортировать массив", allow_abbrev=False,
    )
    sort_parser.add_argument("-m", "--method", choices=sorting.METHODS, required=True,
                            help="алгоритм сортировки")
    sort_parser.add_argument("--order", choices=("asc", "desc"), default="asc",
                            help="asc — по возрастанию, desc — по убыванию")
    sort_parser.add_argument("-i", "--input", help="файл с массивом, иначе ввод с клавиатуры")
    sort_parser.add_argument("-o", "--output", help="файл для отсортированного массива")

    search_parser = commands.add_parser(
        "search", help="найти число в массиве по возрастанию", allow_abbrev=False,
    )
    search_parser.add_argument("-v", "--value", type=int, required=True,
                              help=f"искомое целое число по модулю до {arrays.MAX_SEARCH}")
    search_parser.add_argument("-i", "--input", help="файл с массивом, иначе ввод с клавиатуры")

    select_parser = commands.add_parser(
        "select", help="найти k-е число по величине без полной сортировки",
        allow_abbrev=False,
    )
    select_parser.add_argument("-k", "--rank", type=int, required=True,
                              help="номер статистики от 1 до длины массива")
    select_parser.add_argument("-i", "--input", help="файл с массивом, иначе ввод с клавиатуры")
    select_parser.add_argument("--seed", type=int, help="начальное значение генератора")

    shuffle_parser = commands.add_parser(
        "shuffle", help="перемешать массив", allow_abbrev=False,
    )
    shuffle_parser.add_argument("-i", "--input", help="файл с массивом, иначе ввод с клавиатуры")
    shuffle_parser.add_argument("--seed", type=int, help="начальное значение генератора")
    shuffle_parser.add_argument("-o", "--output", help="файл с перемешанным массивом")
    return parser
