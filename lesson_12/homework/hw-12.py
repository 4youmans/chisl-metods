"""Линейная интерполяция и полином Лагранжа."""
import bisect
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart

OUT = Path(__file__).parent / "screenshots"


def linear(xs, ys, x):
    if len(xs) != len(ys) or len(xs) < 2 or any(a >= b for a, b in zip(xs, xs[1:])):
        raise ValueError("Нужны согласованные строго возрастающие узлы")
    if not xs[0] <= x <= xs[-1]:
        raise ValueError("Точка вне диапазона")
    i = min(max(bisect.bisect_right(xs, x)-1, 0), len(xs)-2)
    t = (x-xs[i])/(xs[i+1]-xs[i])
    return ys[i] + t*(ys[i+1]-ys[i])


def lagrange(xs, ys, x):
    if len(xs) != len(ys) or not xs or len(set(xs)) != len(xs):
        raise ValueError("Нужны уникальные узлы и значения")
    if x in xs:
        return ys[xs.index(x)]
    total = 0.0
    for i, xi in enumerate(xs):
        term = ys[i]
        for j, xj in enumerate(xs):
            if j != i:
                term *= (x-xj)/(xi-xj)
        total += term
    return total


def run():
    cases = [("exp", math.exp), ("abs", abs)]
    for name, f in cases:
        xs = [i/2 for i in range(-4, 5)]
        ys = [f(x) for x in xs]
        grid = [i/50 for i in range(-100, 101)]
        lin = [(x, linear(xs, ys, x)) for x in grid]
        lag = [(x, lagrange(xs, ys, x)) for x in grid]
        e1 = max(abs(y-f(x)) for x, y in lin)
        e2 = max(abs(y-f(x)) for x, y in lag)
        print(f"{name}: макс. ошибка линейной {e1:.3e}, Лагранжа {e2:.3e}")
        chart(OUT/f"{name}.svg", f"Интерполяция · {name}",
              [("Функция", [(x, f(x)) for x in grid]), ("Линейная", lin), ("Лагранж", lag)])
    hours = [8, 10, 14, 16]
    temps = [16.2, 20.1, 24.7, 23.2]
    x = 12
    print("Учебная температура в 12:00:", round(linear(hours, temps, x), 2),
          round(lagrange(hours, temps, x), 2))
    grid = [8+i/20 for i in range(161)]
    chart(OUT/"temperature.svg", "Температура между замерами",
          [("Линейная", [(v, linear(hours, temps, v)) for v in grid]),
           ("Лагранж", [(v, lagrange(hours, temps, v)) for v in grid]),
           ("Замеры", list(zip(hours, temps)))], "Час", "°C")


if __name__ == "__main__":
    run()
