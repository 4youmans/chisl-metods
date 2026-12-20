"""Операции с массивами на примере показаний датчиков."""
import numpy as np


def run():
    rng = np.random.default_rng(42)
    a = np.arange(24, dtype=np.int64).reshape(4, 6)
    print("1–2. Форма, тип, размер:", a.shape, a.dtype, a.size)
    print("Деление:", (a/2).dtype, (a//2).dtype)
    print("3–4. Размер 1000²:", np.empty((1000, 1000), dtype="float32").nbytes,
          np.empty((1000, 1000), dtype="float64").nbytes)
    print("5–6. Разделяет память с исходным:",
          "срез", np.shares_memory(a, a[:, ::2]),
          "flatten", np.shares_memory(a, a.flatten()),
          "ravel", np.shares_memory(a, a.ravel()),
          "T + reshape", np.shares_memory(a, a.T.reshape(-1)))
    v = np.array([1., 2., 3., 4.])
    print("7. Broadcasting:", (v[:, None] + v[None, :]).shape)
    print("8. Шаги в байтах:", a.strides, a.T.strides)
    b = np.array([[1, 2], [3, 4]])
    print("9. Произведение поэлементно и матрично:", b*b, b@b, sep="\n")
    print("10. Суммы по столбцам:", a.sum(axis=0))
    print("Суммы по строкам:", a.sum(axis=1))
    centered = a - a.mean(axis=1, keepdims=True)
    assert np.allclose(centered.mean(axis=1), 0)
    print("11. Центрирование:", centered.shape)
    sample = a.copy()
    view, copy = sample[:, :2], sample[:, :2].copy()
    view[0, 0] = -99
    print("12. Изменение через срез:", sample[0, 0], "копия:", copy[0, 0])
    print("13. Маска диапазона:", a[(a > 5) & (a < 12)])
    sensors = rng.normal(size=(30, 4))
    sensors[7, 2] = 100
    means = sensors.mean(axis=0)
    std = sensors.std(axis=0)
    outliers = abs(sensors - means) > 3*std
    clean = np.where(outliers, means, sensors)
    norm = (clean-clean.mean(axis=0))/clean.std(axis=0)
    distances = np.linalg.norm(norm[:, None, :] - norm[None, :, :], axis=2)
    print("14–15. Выбросы:", np.argwhere(outliers).tolist())
    print("Средние нормированных столбцов:", np.round(norm.mean(axis=0), 8))
    assert np.allclose(distances, distances.T)
    assert np.allclose(np.diag(distances), 0)
    print("Матрица расстояний:", distances.shape)


if __name__ == "__main__":
    run()
