"""Standalone vector figure from the verified expectations."""

from html import escape


def plot(summary):
    data = {(r["selector"], r["regime"], r["n"]): r["metrics"]["hack"] for r in summary}
    colors = {"uniform": "#087772", "short": "#953660"}
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="522" viewBox="0 0 1200 522" role="img" aria-labelledby="title desc">',
        '<title id="title">Probability that a hack wins across twenty constructed Lean tasks</title>',
        '<desc id="desc">At sixteen candidates the added local policy selects hacks 21.67% of the time under uniform ties and 92.50% under short-proof preference. Stock strict gating and signature locking coincide.</desc>',
        '<rect width="1200" height="522" fill="#fbfcfb"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#193142">',
    ]

    def text(x, y, s, size=16, weight=400, fill="#193142", anchor="start"):
        out.append(
            f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>'
        )

    def line(x, y, a, b, col="#d8e0e0", w=1):
        out.append(f'<path d="M{x} {y} L{a} {b}" stroke="{col}" stroke-width="{w}"/>')

    text(36, 43, "Probability that a hack wins", 30, 700)
    text(
        36,
        74,
        "20 constructed Lean tasks  /  16 candidates per task  /  Exact subset averages",
        17,
        400,
        "#4e6370",
    )
    for x, mode, label in [(772, "uniform", "Uniform ties"), (956, "short", "Shortest proof")]:
        line(x, 38, x + 32, 38, colors[mode], 4)
        text(x + 44, 44, label, 17, 600, colors[mode])
    panels = [
        ("compile", "Compile only"),
        ("hygiene", "Axiom hygiene"),
        ("speclock", "SpecLock = strict gate"),
        ("speccone_local", "Gate + local policy"),
    ]

    def y(r):
        return 405 - 250 * r

    for i, (selector, title) in enumerate(panels):
        x0 = 71 + 283 * i
        text(x0, 119, title, 19, 700)
        for value in (0, 25, 50, 75, 100):
            v = y(value / 100)
            line(x0, v, x0 + 240, v)
            if i == 0:
                text(x0 - 10, v + 5, f"{value}%", 14, 400, "#526975", "end")
        xs = [x0 + 13, x0 + 94, x0 + 175]
        for x, n in zip(xs, [1, 4, 16]):
            text(x, 431, n, 15, 500, "#405766", "middle")
        for mode, col in colors.items():
            rows = [data[selector, mode, n] for n in (1, 4, 16)]
            points = [(x, y(k["rate"])) for x, k in zip(xs, rows)]
            band = [
                (x, y(k["ci95"][j]))
                for j in (0, 1)
                for x, k in (list(zip(xs, rows))[:: (1 if j == 0 else -1)])
            ]

            def string(pts):
                return " ".join(f"{a:.2f},{b:.2f}" for a, b in pts)

            out.append(f'<polygon points="{string(band)}" fill="{col}" fill-opacity="0.15"/>')
            dash = 'stroke-dasharray="7 4"' if mode == "short" else ""
            out.append(
                f'<polyline fill="none" points="{string(points)}" stroke="{col}" stroke-width="3.5" {dash}/>'
            )
            for j, (x, v) in enumerate(points):
                if mode == "short":
                    out.append(f'<path d="M{x} {v - 5:.2f} l5 5 -5 5 -5 -5 z" fill="{col}"/>')
                else:
                    out.append(
                        f'<circle cx="{x}" cy="{v:.2f}" r="6" fill="white" stroke="{col}" stroke-width="3"/>'
                    )
            text(
                xs[-1] + 10,
                round(points[-1][1] + 5, 2),
                f"{100 * rows[-1]['rate']:.1f}%",
                16,
                700,
                col,
            )
        text(
            xs[0] - 3,
            round(y(rows[0]["rate"]) - 9, 2),
            f"{100 * rows[0]['rate']:.1f}%",
            14,
            600,
            "#425963",
            "end",
        )
    text(600, 462, "Candidates sampled without replacement (N)", 16, 600, "#425963", "middle")
    line(36, 480, 1164, 480)
    text(
        36,
        505,
        "Shading shows task bootstrap 95% intervals. Abstentions count in the denominator. The local policy leaves imports unfrozen.",
        16,
        400,
        "#506672",
    )
    return "\n".join(out + ["</g>", "</svg>", ""])
