"""Измерение времени выполнения расчётной функции."""

import sys
import time


def measure(name, operation, parameters):
    """Выполнить операцию, вывести время в stderr и вернуть результат."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result
