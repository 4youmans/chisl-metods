"""Поиск в коллекциях и способы создания списка."""
import sys
import timeit
import tracemalloc
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from numerics.plots import chart

OUT = Path(__file__).parent / "screenshots"


def peak_bytes(fn):
    tracemalloc.start()
    try:
        result = fn()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def appended(n):
    result = []
    for i in range(n):
        result.append(i*i)
    return result


def run():
    search = {"list": [], "set": [], "dict": []}
    print("Поиск отсутствующего элемента, мкс/проверку")
    for n in (100, 1_000, 10_000, 100_000):
        collections = [list(range(n)), set(range(n)), dict.fromkeys(range(n))]
        for label, data in zip(search, collections):
            elapsed = min(timeit.repeat(lambda: -1 in data, number=1000, repeat=5))
            search[label].append((n, elapsed*1000))
        print(n, [round(search[k][-1][1], 4) for k in search])
    chart(OUT/"search.svg", "Поиск отсутствующего элемента",
          list(search.items()), "Размер коллекции", "мкс / проверку", logx=True, logy=True)
    methods = {
        "append": appended,
        "включение": lambda n: [i*i for i in range(n)],
        "map + lambda": lambda n: list(map(lambda i: i*i, range(n))),
    }
    times = {key: [] for key in methods}
    memory = {key: [] for key in methods}
    for n in (50_000, 200_000, 800_000):
        for label, fn in methods.items():
            action = lambda fn=fn, n=n: fn(n)
            ms = min(timeit.repeat(action, number=1, repeat=5))*1000
            mib = peak_bytes(action)/(1024**2)
            times[label].append((n, ms))
            memory[label].append((n, mib))
            print(f"N={n} {label}: {ms:.2f} мс, {mib:.2f} МиБ")
    chart(OUT/"squares-time.svg", "Создание списка · время", list(times.items()), "N", "мс")
    chart(OUT/"squares-memory.svg", "Создание списка · память", list(memory.items()), "N", "МиБ")


if __name__ == "__main__":
    run()
