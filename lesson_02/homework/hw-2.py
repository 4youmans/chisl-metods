"""Обусловленность задачи и устойчивость вычислений."""
import math
import sys
from decimal import Decimal, localcontext
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart

OUT = Path(__file__).parent / "screenshots"


def relative(value, reference):
    return float(abs(Decimal(value) - reference) / abs(reference))


def run():
    print("1. Числа обусловленности")
    for name, x, f, df in [("sqrt", 1e-8, 1e-4, 5000),
                            ("log", 1.001, math.log(1.001), 1/1.001),
                            ("x-1", 1.000001, 1e-6, 1),
                            ("sin", math.pi/2, 1, math.cos(math.pi/2))]:
        print(name, abs(x*df/f))
    a, b, delta = 1+1e-8, 1.0, 1e-9
    print("2. cond по a и b:", abs(a/(a-b)), abs(b/(a-b)))
    print("Изменение результата:", ((a+delta)-b)-(a-b))
    print("3. Корни x²-2x+1-ε")
    for eps in (1e-2, 1e-4, 1e-6):
        print(eps, 1-math.sqrt(eps), 1+math.sqrt(eps))
    print("4. Хорошо обусловленная функция exp(x)-1 около нуля")
    for x in (1e-4, 1e-8, 1e-12, 1e-16):
        print(x, math.exp(x)-1, math.expm1(x))
    with localcontext() as ctx:
        ctx.prec = 70
        print("\n5. Малый корень квадратного уравнения")
        for b in (1e4, 1e8, 1e12):
            d = Decimal(str(b))
            ref = -2 / (d + (d*d-4).sqrt())
            naive = (-b+math.sqrt(b*b-4))/2
            stable = -2/(b+math.sqrt(b*b-4))
            print(f"b={b:.0e}: {relative(naive, ref):.2e} / {relative(stable, ref):.2e}")
        print("\n6–8. Ошибки устойчивых и прямых формул")
        bad, good = [], []
        for x in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10):
            d = Decimal(str(x))
            # Ряд для (1-cos x)/x² с высокой точностью
            ref = Decimal(1)/2 - d*d/24 + d**4/720 - d**6/40320
            direct = (1-math.cos(x))/(x*x)
            stable = 2*math.sin(x/2)**2/(x*x)
            e1, e2 = relative(direct, ref), relative(stable, ref)
            print(f"x={x:.0e}: cos {e1:.2e}, sin {e2:.2e}")
            bad.append((x, max(e1, 1e-18)))
            good.append((x, max(e2, 1e-18)))
        chart(OUT/"cos-error.svg", "Потеря точности при 1 − cos(x)",
              [("Прямой расчёт", bad), ("Тождество", good)], "x", "Относительная ошибка",
              logx=True, logy=True)
        for x in (1e4, 1e8, 1e12, 1e14, 1e16):
            d = Decimal(str(x))
            ref = 1/((d+1).sqrt()+d.sqrt())
            print(f"√ при {x:.0e}: {relative(math.sqrt(x+1)-math.sqrt(x), ref):.2e}")
        for x in (1e-2, 1e-8, 1e-12, 1e-16):
            ref = (1+Decimal(str(x))).ln()
            print(f"log1p при {x:.0e}: {relative(math.log1p(x), ref):.2e}")


if __name__ == "__main__":
    run()
