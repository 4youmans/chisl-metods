"""Сравнение циклов Python и векторных операций NumPy."""
import time
import numpy as np


def measure(fn, data):
    times = []
    for _ in range(3):
        start = time.perf_counter()
        result = fn(data)
        times.append(time.perf_counter()-start)
    return result, min(times)


def run():
    rng = np.random.default_rng(21)
    x = rng.normal(size=300_000)
    matrix = rng.normal(size=(200_000, 5))
    cases = [
        ("сумма", lambda a: sum(a), lambda a: np.sum(a), x),
        ("среднее", lambda a: sum(a)/len(a), lambda a: np.mean(a), x),
        ("sin + x²", lambda a: [np.sin(v)+v*v for v in a], lambda a: np.sin(a)+a*a, x),
        ("ограничение", lambda a: [min(1, max(-1, v)) for v in a], lambda a: np.clip(a, -1, 1), x),
        ("суммы строк", lambda a: [sum(row) for row in a], lambda a: a.sum(axis=1), matrix),
        ("центрирование", lambda a: [[v-m for v in row] for row, m in
                                      zip(a, [sum(r)/len(r) for r in a])],
         lambda a: a-a.mean(axis=1, keepdims=True), matrix),
        ("максимум", lambda a: max(a), lambda a: a.max(), x),
        ("фильтр", lambda a: [v for v in a if v > 1], lambda a: a[a > 1], x),
        ("модуль", lambda a: [abs(v) for v in a], lambda a: np.abs(a), x),
        ("диапазон", lambda a: [v for v in a if -1 < v < 1],
         lambda a: a[(a > -1) & (a < 1)], x),
    ]
    for name, loop, vector, data in cases:
        first, t1 = measure(loop, data)
        second, t2 = measure(vector, data)
        assert np.allclose(first, second)
        print(f"{name:16} {t1*1000:9.2f} / {t2*1000:9.2f} мс  {t1/t2:6.1f}×")
    def loop_columns(a):
        rows = [sum(row) for row in a]
        best = [max(range(len(a)), key=lambda i: a[i, j]) for j in range(a.shape[1])]
        return rows, [a[i, j] for j, i in enumerate(best)], best

    def vector_columns(a):
        return a.sum(axis=1), a.max(axis=0), a.argmax(axis=0)

    slow, t1 = measure(loop_columns, matrix)
    fast, t2 = measure(vector_columns, matrix)
    row_sums, maxima, indices = fast
    for a, b in zip(slow, fast):
        assert np.allclose(a, b)
    assert np.allclose(maxima, matrix[indices, np.arange(matrix.shape[1])])
    print("11. Строки:", row_sums.shape, "максимумы:", maxima.round(3), "индексы:", indices)
    print(f"Цикл / NumPy: {t1*1000:.2f} / {t2*1000:.2f} мс, {t1/t2:.1f}×")


if __name__ == "__main__":
    run()
