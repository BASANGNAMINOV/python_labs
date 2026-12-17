"""Небольшие сравнения скорости list, deque и связного списка."""

import csv
import timeit
from collections import deque
from pathlib import Path

from .linked_list import ll_prepend


def bench_queue(n):
    """Сравнить удаление n элементов из list и deque."""
    def use_list():
        values = list(range(n))
        for _ in range(n):
            values.pop(0)

    def use_deque():
        values = deque(range(n))
        for _ in range(n):
            values.popleft()

    return timeit.timeit(use_list, number=1), timeit.timeit(use_deque, number=1)


def bench_prepend(n):
    """Сравнить n вставок в начало list и связного списка."""
    def use_list():
        values = []
        for value in range(n):
            values.insert(0, value)

    def use_linked_list():
        head = None
        for value in range(n):
            head = ll_prepend(head, value)

    return timeit.timeit(use_list, number=1), timeit.timeit(use_linked_list, number=1)


def run_benchmarks():
    """Запустить измерения, вывести таблицу и сохранить CSV."""
    rows = []
    for n in (10_000, 100_000):
        list_time, deque_time = bench_queue(n)
        rows.append(("очередь: удаление", n, list_time, deque_time,
                     list_time / deque_time if deque_time else 0))

        list_time, linked_time = bench_prepend(n)
        rows.append(("вставка в начало", n, list_time, linked_time,
                     list_time / linked_time if linked_time else 0))

    print(f"{'Операция':<22} {'n':>9} {'list, с':>12} {'deque/ll, с':>14} {'Разница':>10}")
    for operation, n, list_time, other_time, ratio in rows:
        print(f"{operation:<22} {n:>9} {list_time:>12.6f} {other_time:>14.6f} {ratio:>9.2f}x")

    output = Path(__file__).resolve().parents[2] / "data" / "lab10" / "bench.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["operation", "n", "list_seconds", "deque_or_linked_seconds", "ratio"])
        writer.writerows(rows)
    print(f"\nРезультаты сохранены: {output}")


if __name__ == "__main__":
    run_benchmarks()
