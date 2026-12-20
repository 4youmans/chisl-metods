"""Метод Якоби для сеточной задачи и пример перестановки строк."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart

OUT = Path(__file__).parent / "screenshots"


def jacobi(a, b, tolerance=1e-8, limit=30000, initial=None):
    a, b = np.asarray(a, float), np.asarray(b, float)
    diagonal = np.diag(a)
    if np.any(diagonal == 0):
        raise ValueError("Нулевая диагональ")
    off = a-np.diag(diagonal)
    x = np.zeros_like(b) if initial is None else np.array(initial, float, copy=True)
    history = []
    for k in range(1, limit+1):
        x = (b-off@x)/diagonal
        residual = float(np.linalg.norm(a@x-b, ord=np.inf))
        history.append((k, residual))
        if not np.isfinite(residual):
            return x, history, False
        if residual <= tolerance:
            return x, history, True
    return x, history, False


def poisson(n):
    h = 1/(n+1)
    a = (2*np.eye(n)-np.eye(n, k=1)-np.eye(n, k=-1))/(h*h)
    return a, np.ones(n), np.arange(1, n+1)*h


def run():
    series = []
    for n in (20, 50):
        a, b, grid = poisson(n)
        x, log, ok = jacobi(a, b)
        exact = grid*(1-grid)/2
        rho = np.cos(np.pi/(n+1))
        print(f"n={n}: шагов={len(log)}, сходится={ok}, ρ={rho:.6f}, "
              f"ошибка={np.max(abs(x-exact)):.3e}")
        assert ok
        stride = max(1, len(log)//180)
        series.append((f"n={n}", log[::stride]+[log[-1]]))
    chart(OUT/"convergence.svg", "Якоби · уменьшение невязки",
          series, "Итерация", "Норма невязки", logy=True)
    a = np.array([[1., 4.], [3., 1.]])
    b = np.array([5., 4.])
    for label, aa, bb in (("исходная", a, b), ("после обмена", a[::-1], b[::-1])):
        x, log, ok = jacobi(aa, bb, limit=40)
        print(label, "сходится:", ok, "невязка:", f"{log[-1][1]:.3e}")


if __name__ == "__main__":
    run()
