"""Билет 12. Численное дифференцирование по табличным данным."""

import math


# Значения из таблицы в билете
x = [0.0, 0.1, 0.2, 0.3, 0.4]
y = [0.0, 0.0998334, 0.1986693, 0.2955202, 0.3894183]
h = 0.1
i = 2  # Точка x = 0.2

# Три способа вычислить производную
forward = (y[i + 1] - y[i]) / h
backward = (y[i] - y[i - 1]) / h
central = (y[i + 1] - y[i - 1]) / (2 * h)

# Точное значение производной sin(x) равно cos(x)
exact = math.cos(x[i])
print(f"Точка x = {x[i]}, шаг h = {h}")
print(f"Точная производная: {exact:.7f}\n")

for name, value in [("Вперёд", forward), ("Назад", backward), ("Центральная", central)]:
    absolute_error = abs(value - exact)
    relative_error = absolute_error / abs(exact) * 100
    print(f"{name}: {value:.6f}")
    print(f"  Абсолютная погрешность: {absolute_error:.7f}")
    print(f"  Относительная погрешность: {relative_error:.3f}%")
