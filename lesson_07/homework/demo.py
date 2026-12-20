"""Учебный пример матричных операций."""
import numpy as np

if __name__ == "__main__":
    a = np.array([[1., 2.], [3., 4.]])
    v = np.array([2., -1.])
    print("Транспонирование:\n", a.T)
    print("Образ вектора:", a @ v)
    print("Определитель:", np.linalg.det(a))
    print("Решение Ax=b:", np.linalg.solve(a, v))
    assert np.allclose(a @ np.linalg.solve(a, v), v)
