"""Аппроксимация шумных данных методом наименьших квадратов."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart


def run():
    x = np.arange(12, dtype=float)
    y = 1.8*x + 3 + np.random.default_rng(42).normal(0, 1.2, len(x))
    design = np.column_stack((x, np.ones_like(x)))
    coefficients, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    fitted = design @ coefficients
    rmse = np.sqrt(np.mean((fitted-y)**2))
    print(f"Модель y={coefficients[0]:.3f}x+{coefficients[1]:.3f}, "
          f"RMSE={rmse:.3f}, ранг={rank}")
    chart(Path(__file__).parent/"screenshots"/"fit.svg", "Линейная аппроксимация",
          [("Измерения", list(zip(x, y))), ("Модель", list(zip(x, fitted)))])


if __name__ == "__main__":
    run()
