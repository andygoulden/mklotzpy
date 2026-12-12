"""
How deep must a screw go into a tapped hole so that the screw breaks before the threads strip? This is the
minimum length of engagement.

### How it works

The tensile area of the screw is `At = π/4 (D - 0.938194 p)²`. The thread's shear area must be twice that, so
the length is `2 At / (½ π (D - 0.64952 p))`.

This assumes that the screw and the hole are the same material. If the screw is stronger, multiply the
length by `J`, the screw's tensile strength divided by the hole's.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    u = "in" if v.units == "i" else "mm"
    d = v.di if v.units == "i" else v.dm
    if v.units == "i":
        need(v.tpi > 0, "The pitch must be greater than zero.")
    p = 1 / v.tpi if v.units == "i" else v.pm
    need(d > 0 and 0 < p < d / .95, "The pitch must be greater than zero and less than the diameter.")
    need(v.j > 0, "The strength ratio must be greater than zero.")
    dp, at = d - .64952 * p, .25 * PI * (d - .938194 * p) ** 2
    ass = .5 * PI * dp
    le = 2 * at / ass
    k = max(1.0, v.j)
    out.main("Length of thread engagement", le * k, u)
    out.main("Number of threads engaged", le * k / p)
    if k > 1:
        out.value("Length before allowing for strength", le, u)
    out.value("Pitch circle diameter of thread", dp, u)
    out.value("Screw tensile area", at, f"{u}²")
    out.value("Thread shear area per unit length", ass, f"{u}²/{u}")
    out.d, out.p, out.le, out.u = d, p, le * k, u


def draw(v, out):
    d, p, le = out.d, out.p, out.le
    r, h = d / 2, .6 * p
    g = Drawing("Screw in a tapped hole")
    n = max(2, math.ceil(le / p))
    above = max(2, round(.5 * d / p))
    W = 1.6 * d
    g.poly([(-W, 0), (W, 0), (W, -(n + 1.5) * p - .3 * d), (-W, -(n + 1.5) * p - .3 * d)])
    side = []
    for i in range(-above * 2, 2 * n + 1):
        side.append((r if i % 2 else r - h, -i * p / 2))
    g.poly([(-x, y) for x, y in side] + [(x, y - 0) for x, y in reversed(side)], TOOL, TOOLINK, 1)
    g.axis(0, above * p + .2 * d, 0, -(n + 1) * p)
    g.line(r, -le, 1.35 * d, -le, DIM, .8)
    g.dim(1.25 * d, -le, 1.25 * d, 0, f"{fx(le)} {out.u}", 0)
    g.dim(-r, above * p, r, above * p, f"ø {fg(d)}", 12)
    return g


calc = Calculator(
    "Length of thread engagement",
    "Minimum thread depth so that the screw breaks before the thread strips.",
    [Choice("units", "Units", [("i", "Inches"), ("m", "Metric")]),
     Num("di", "Basic diameter of screw", 0.25, "in", show=lambda v: v.units == "i"), Num("tpi", "Pitch of screw", 20.0, "tpi", show=lambda v: v.units == "i"),
     Num("dm", "Basic diameter of screw", 4.0, "mm", show=lambda v: v.units == "m"), Num("pm", "Pitch of screw", 0.7, "mm", show=lambda v: v.units == "m"),
     Num("j", "Screw strength / hole strength (J)", 1.0, help="1 when both are the same material")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
