"""Проверка невязки решения линейной системы."""
import numpy as np

if __name__ == "__main__":
    a = np.array([[4., 1.], [2., 3.]])
    b = np.array([9., 8.])
    x = np.linalg.solve(a, b)
    print("Решение:", x)
    print("Норма невязки:", np.linalg.norm(a @ x-b))
    print("Число обусловленности:", np.linalg.cond(a))
