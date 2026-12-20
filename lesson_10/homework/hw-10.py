"""Метод Гаусса с опциональным выбором главного элемента."""
import numpy as np


def gaussian(a, b, pivot=True, tolerance=1e-12):
    a = np.array(a, dtype=float, copy=True)
    b = np.array(b, dtype=float, copy=True)
    if a.ndim != 2 or a.shape[0] != a.shape[1] or b.shape != (a.shape[0],):
        raise ValueError("Ожидается квадратная матрица и вектор")
    n = len(b)
    swaps = 0
    for col in range(n):
        row = col + int(np.argmax(abs(a[col:, col]))) if pivot else col
        if abs(a[row, col]) <= tolerance:
            raise ValueError("Нулевой или слишком малый ведущий элемент")
        if row != col:
            a[[col, row]] = a[[row, col]]
            b[[col, row]] = b[[row, col]]
            swaps += 1
        for i in range(col+1, n):
            factor = a[i, col]/a[col, col]
            a[i, col:] -= factor*a[col, col:]
            b[i] -= factor*b[col]
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = (b[i]-a[i, i+1:] @ x[i+1:])/a[i, i]
    return x, swaps


def run():
    systems = [
        ("A", [[4, 1, 1], [1, 5, 2], [1, 2, 6]], [5, 8, 9]),
        ("B", [[1, 2, 3], [4, 8, 1], [3, 1, 5]], [6, 13, 9]),
        ("C", [[1e-10, 1], [1, 1]], [1, 2]),
    ]
    for name, a, b in systems:
        a, b = np.array(a, float), np.array(b, float)
        ref = np.linalg.solve(a, b)
        print(f"Система {name}, cond={np.linalg.cond(a):.3g}")
        for pivot in (False, True):
            try:
                x, swaps = gaussian(a, b, pivot)
            except ValueError as exc:
                if pivot:
                    raise
                print(f"  pivot=False: {exc}; нужна перестановка")
                continue
            print(f"  pivot={pivot}: x={x.round(7)}, перестановок={swaps}, "
                  f"невязка={np.linalg.norm(a@x-b):.2e}, ошибка={np.linalg.norm(x-ref):.2e}")
            assert np.allclose(x, ref, rtol=1e-5, atol=1e-7)
        print("  Диагональное преобладание:",
              bool(np.all(abs(np.diag(a)) > abs(a).sum(axis=1)-abs(np.diag(a)))))


if __name__ == "__main__":
    run()
