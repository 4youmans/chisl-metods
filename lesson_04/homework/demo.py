"""Дополнительная демонстрация измерения времени."""
from statistics import median
from time import perf_counter


def elapsed(function, repetitions=5):
    results = []
    for _ in range(repetitions):
        start = perf_counter()
        answer = function()
        results.append(perf_counter()-start)
    return answer, median(results)


if __name__ == "__main__":
    value, seconds = elapsed(lambda: sum(range(1_000_000)))
    print(f"Сумма {value}, медиана {seconds:.6f} с")
