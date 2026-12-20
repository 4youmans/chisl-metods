"""Погрешности и округление. Все примеры используют учебные данные."""
import math
import sys
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart

OUT = Path(__file__).parent / "screenshots"


def errors(approx, exact):
    absolute = abs(approx - exact)
    relative = absolute / abs(exact) if exact else (0 if not absolute else math.inf)
    return absolute, relative


def condition(x, value, derivative):
    return abs(x * derivative / value) if value else math.inf


def run():
    print("1. Абсолютная и относительная ошибки")
    for approx, exact in [(3.14, math.pi), (2.718, math.e), (9.8, 9.81), (0.333, 1/3)]:
        a, r = errors(approx, exact)
        print(f"{approx:g}: Δ={a:.6g}, δ={100*r:.5g}%")
    print("\n2. Мост и болт")
    for name, a, b in [("мост, м", 1247, 1250), ("болт, мм", 9.7, 10)]:
        d, r = errors(a, b)
        print(f"{name}: Δ={d:.3g}, δ={r:.3%}")
    print("3. Для нулевого эталона относительная ошибка может быть бесконечной:", errors(1, 0))
    print("4. Интервал для x*=47.3/(1±0.001):", 47.3/1.001, 47.3/0.999)
    print("5. Порог |T| при 0.5% и 0.3 °C:", 0.3/0.005)
    print("6. Значащие цифры в десятичной записи")
    for text in ("0.004520", "1.200", "10.03", "0.03050"):
        digits = Decimal(text).as_tuple().digits
        print(text, "число цифр", len(digits), "научная запись", f"{Decimal(text):E}")
    print("1200 и 250000 без указания точности допускают разные трактовки.")
    print("7. Результат с согласованным разрядом: 4.74 ± 0.02")
    print("8. Округление половин к чётному:", [round(x) for x in (0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5)])
    halves = [Decimal(k) + Decimal("0.5") for k in range(10)]
    even = sum(x.to_integral_value(rounding=ROUND_HALF_EVEN) - x for x in halves)
    up = sum(Decimal(math.floor(x + Decimal("0.5"))) - x for x in halves)
    print(f"9. Сдвиг на равномерном наборе из 10 половин: к чётному {even}, вверх {up}")
    print("При 10⁶ равномерных половин суммарный сдвиг вверх:", up*100000)
    print("\n10. Обусловленность")
    for name, x, f, df in [("sqrt", 1e-8, 1e-4, 5000),
                           ("ln", 1.001, math.log(1.001), 1/1.001),
                           ("x-1", 1.000001, 0.000001, 1),
                           ("sin", math.pi/2, 1, math.cos(math.pi/2))]:
        print(name, f"{condition(x, f, df):.6g}")
    print("11. Сдвиг двойного корня при возмущении:")
    for eps in (1e-2, 1e-4, 1e-6):
        print(f"ε={eps:g}, |Δx|={math.sqrt(eps):g}")
    print("12. Потеря точности при вычитании близких корней:")
    series = []
    direct, stable = [], []
    with localcontext() as ctx:
        ctx.prec = 70
        for power in (4, 8, 12, 14, 16):
            x = 10.0**power
            d = Decimal(10)**power
            ref = 1 / ((d+1).sqrt() + d.sqrt())
            a = math.sqrt(x+1) - math.sqrt(x)
            b = 1 / (math.sqrt(x+1) + math.sqrt(x))
            ea = float(abs(Decimal(a)-ref)/ref)
            eb = float(abs(Decimal(b)-ref)/ref)
            direct.append((x, max(ea, 1e-18)))
            stable.append((x, max(eb, 1e-18)))
            print(f"x={x:.0e}: прямой {ea:.2e}, рациональный {eb:.2e}")
    chart(OUT / "cancellation.svg", "Разность квадратных корней",
          [("Прямая формула", direct), ("Рациональная", stable)], "x, лог. шкала",
          "Относительная ошибка", logx=True, logy=True)
    print("На логарифмическом графике ошибки ниже 10⁻¹⁸ показаны на уровне 10⁻¹⁸.")
    values = [1e16, 1.0, -1e16]
    naive = 0.0
    for value in values:
        naive += value
    print("13. Сумма вручную и math.fsum:", naive, math.fsum(values))
    print("14. Десятичная сумма:", Decimal("0.1") + Decimal("0.2"))
    for values in ([1., 2., 3., 1e-320], [1e300, 1., -1e300], [math.inf, -math.inf]):
        try:
            print("  fsum", values, math.fsum(values))
        except ValueError:
            print("  fsum: сумма +inf и -inf не определена")
    print("15. log(1+x) и log1p(x) при x=1e-16:", math.log(1+1e-16), math.log1p(1e-16))


if __name__ == "__main__":
    run()
