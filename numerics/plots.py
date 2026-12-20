"""Небольшой генератор SVG-графиков без графических зависимостей."""
from html import escape
from math import isfinite, log10
from pathlib import Path

COLORS = ("#007e87", "#d05b28", "#6654b5", "#477f38")


def chart(path, title, series, xlabel="x", ylabel="y", *, logx=False, logy=False):
    """series содержит пары (название, последовательность точек (x, y))."""
    def transform(v, logarithmic):
        return log10(v) if logarithmic else v

    prepared = []
    for label, points in series:
        clean = [(transform(x, logx), transform(y, logy)) for x, y in points
                 if isfinite(x) and isfinite(y) and (not logx or x > 0) and (not logy or y > 0)]
        if clean:
            prepared.append((label, clean))
    if not prepared:
        raise ValueError("Нет точек для графика")
    xs = [x for _, points in prepared for x, _ in points]
    ys = [y for _, points in prepared for _, y in points]
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    if xmin == xmax:
        xmin, xmax = xmin - 0.5, xmax + 0.5
    if ymin == ymax:
        ymin, ymax = ymin - 0.5, ymax + 0.5
    left, top, width, height = 100, 72, 680, 315
    def px(x):
        return left + width * (x - xmin) / (xmax - xmin)
    def py(y):
        return top + height * (ymax - y) / (ymax - ymin)
    def tick(v, logarithmic):
        return f"{10 ** v:.2g}" if logarithmic else f"{v:.3g}"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="500" viewBox="0 0 840 500">',
             '<rect width="840" height="500" rx="14" fill="#f7fafb"/>',
             '<g font-family="Arial,sans-serif" fill="#183342">',
             f'<text x="24" y="34" font-size="21" font-weight="bold">{escape(title)}</text>',
             '<text x="816" y="34" font-size="13" text-anchor="end" fill="#52717c">4youmans</text>']
    for i in range(6):
        xval = xmin + (xmax - xmin) * i / 5
        yval = ymin + (ymax - ymin) * i / 5
        x, y = px(xval), py(yval)
        parts += [f'<path d="M{x:.2f} {top}v{height}" stroke="#dce6e9"/>',
                  f'<path d="M{left} {y:.2f}h{width}" stroke="#dce6e9"/>',
                  f'<text x="{x:.2f}" y="407" text-anchor="middle" font-size="12">{tick(xval, logx)}</text>',
                  f'<text x="88" y="{y+4:.2f}" text-anchor="end" font-size="12">{tick(yval, logy)}</text>']
    parts.append(f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="none" stroke="#71909a"/>')
    for index, (label, points) in enumerate(prepared):
        color = COLORS[index % len(COLORS)]
        coords = " ".join(f"{px(x):.2f},{py(y):.2f}" for x, y in points)
        parts.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>')
        for x, y in points:
            parts.append(f'<circle cx="{px(x):.2f}" cy="{py(y):.2f}" r="2.7" fill="{color}"/>')
    parts += [f'<text x="440" y="428" text-anchor="middle" font-size="14">{escape(xlabel)}</text>',
              f'<text transform="translate(22 230) rotate(-90)" text-anchor="middle" font-size="14">{escape(ylabel)}</text>']
    for i, (label, _) in enumerate(prepared):
        x = 25 + i * (790 / len(prepared))
        parts += [f'<path d="M{x:.1f} 467h20" stroke="{COLORS[i % len(COLORS)]}" stroke-width="3"/>',
                  f'<text x="{x+26:.1f}" y="472" font-size="12">{escape(label)}</text>']
    parts.append("</g></svg>")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts), encoding="utf-8")
