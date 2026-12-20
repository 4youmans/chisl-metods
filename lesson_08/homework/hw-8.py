"""Поиск корня делением отрезка пополам."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart

OUT = Path(__file__).parent / "screenshots"


def bisect_root(f, left, right, tolerance=1e-6, limit=200):
    if not left < right or tolerance <= 0 or limit < 1:
        raise ValueError("Нужны a < b, eps > 0 и положительный лимит")
    fl, fr = f(left), f(right)
    if not all(math.isfinite(v) for v in (fl, fr)):
        raise ValueError("Невалидное значение функции")
    if fl == 0:
        return left, []
    if fr == 0:
        return right, []
    if (fl > 0) == (fr > 0):
        raise ValueError("На концах нет смены знака")
    journal = []
    for step in range(1, limit+1):
        middle = left + (right-left)/2
        fm = f(middle)
        if not math.isfinite(fm):
            raise ValueError("Невалидное значение функции")
        journal.append((step, left, right, middle, fm))
        if fm == 0 or (right-left)/2 <= tolerance:
            return middle, journal
        if middle == left or middle == right:
            raise ArithmeticError("Достигнут предел точности float")
        if (fl > 0) == (fm > 0):
            left, fl = middle, fm
        else:
            right, fr = middle, fm
    raise RuntimeError("Превышено число итераций")


def run():
    f = lambda x: x**3-2*x-5
    root, log = bisect_root(f, 2, 3)
    print(f"Корень {root:.9f}, невязка {f(root):.3e}, шагов {len(log)}")
    print("Первые три шага:")
    for row in log[:3]:
        print(row)
    g = lambda x: x**3-4*x
    for a, b in ((-3, -1), (-1, 1), (1, 3)):
        r, steps = bisect_root(g, a, b)
        print(f"[{a}, {b}]: {r:.6f}, шагов {len(steps)}")
    eps_values = [10.**(-k) for k in range(2, 10)]
    counts = [(eps, len(bisect_root(lambda x: math.exp(x)-3*x, 0, 1, eps)[1]))
              for eps in eps_values]
    chart(OUT/"iterations.svg", "Бисекция · точность и число шагов",
          [("Итерации", counts)], "Допуск ε", "Число шагов", logx=True)
    chart(OUT/"cubic.svg", "Корни x³ − 4x",
          [("f(x)", [(i/25, g(i/25)) for i in range(-75, 76)])], "x", "f(x)")


if __name__ == "__main__":
    run()
