"""
Measure the angle of a tapered round part accurately. Lay it in a precision V-block on a sine bar, and adjust
the stack under the sine bar until an indicator reads the same all along the top of the part.

Give the stack height to find the part's taper, or the taper to find the stack to set. The stack is also
made up from a standard 81-piece inch gauge-block set. The method is in *Machinery's Handbook*.

### How it works

With V-block angle `D` and part angle `A`, the part's centre line slopes at `C` to the V, where
`sin C = sin(A/2) / sin(D/2)`. The top of the part is level when the sine bar is at `B = C + A/2`. In reverse,
`tan(A/2) = sin B / (cos B + 1/sin(D/2))`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gageblocks import report


def compute(v, out):
    need(0 < v.D < 180 and v.L > 0, "The V angle must be between 0 and 180 degrees, and the sine bar length greater than zero.")
    if v.find == "a":
        need(0 < v.h < v.L, "The stack must be lower than the sine bar is long.")
        h, B = v.h, asnd(v.h / v.L)
        A = 2 * atand(sind(B) / (cosd(B) + 1 / sind(v.D / 2)))
    else:
        A = v.A
        need(0 < A < v.D, "The taper must be greater than zero and less than the V angle.")
        B = asnd(sind(A / 2) / sind(v.D / 2)) + A / 2
        h = v.L * sind(B)
    C = asnd(sind(A / 2) / sind(v.D / 2))
    out.value("Taper included angle (A)", A, "deg", main=v.find == "a")
    out.value("", dms(A))
    out.value("Sine bar stack height", h, "in", main=v.find == "h")
    out.value("Taper half angle (A/2)", A / 2, "deg")
    out.value("Sine bar angle (B)", B, "deg")
    out.value("Angle between part and V (C)", C, "deg")
    out.value("Taper on diameter", 24 * tand(A / 2), "in/ft")
    out.b = report(out, h) if v.find == "h" else []
    out.A, out.B, out.h = A, B, h


def draw(v, out):
    g = Drawing("Part in V-block on sine bar")
    L, B, h2 = 1.0, out.B, out.A / 2
    u, n = (cosd(B), sind(B)), (-sind(B), cosd(B))
    P = lambda s, t: (s * u[0] + t * n[0], s * u[1] + t * n[1])
    rr = .05
    c1, c2 = (0, rr), (cosd(B), rr + sind(B))
    g.poly([(p[0] + c1[0], p[1] + c1[1]) for p in (P(-.06, 0), P(1.06, 0), P(1.06, .11), P(-.06, .11))], PART2)
    for c in (c1, c2):
        g.circle(*c, rr, HOLE)
    if sind(B) > .004:
        g.rect(c2[0] - .07, 0, c2[0] + .07, sind(B), TOOL, TOOLINK)
        g.leader(c2[0] + .07, sind(B) / 2, f"stack {fx(out.h)}", 56, 4, TOOLINK)
    g.line(-.15, 0, 1.35, 0, INK, 2)
    r0 = .13
    ln = min(.7, .85 * r0 / tand(h2))
    base = lambda s, t: tuple(a + b for a, b in zip(P(s, t + .11), c1))
    a0 = base(.14, .16 + 0)
    ax = (cosd(h2), sind(h2))
    apex = (a0[0] + r0 / tand(h2) * ax[0], a0[1] + r0 / tand(h2) * ax[1])
    pt = lambda s, r: (a0[0] + s * ax[0] - r * ax[1], a0[1] + s * ax[1] + r * ax[0])
    r1 = r0 - ln * tand(h2)
    g.poly([pt(0, -r0), pt(ln, -r1), pt(ln, r1), pt(0, r0)], PART)
    g.poly([base(.1, 0), base(.9, 0), base(.9, .13), base(.1, .13)], "#e6ebf0")
    g.text(*base(.5, .06), "V-block", size=11)
    g.line(pt(0, r0)[0] - .1, pt(0, r0)[1], pt(ln, r1)[0] + .15, pt(0, r0)[1], TOOLINK, 1.2, DASH)
    g.text(pt(ln / 2, r0)[0], pt(0, r0)[1], "indicator reads level", dy=-10, size=11, color=TOOLINK)
    g.caption = f"Part taper {fx(out.A)}°   Sine bar {fx(B)}°"
    return g


calc = Calculator(
    "Taper measurement with a V-block",
    "Measure or set a conical part with a V-block and sine bar.",
    [Num("D", "V-block included angle (D)", 90.0, "deg"), Num("L", "Sine bar length (L)", 5.0, "in"),
     Choice("find", "Find", [("a", "Part angle from stack height"), ("h", "Stack height from part angle")]),
     Num("h", "Stack height", 0.9947, "in", show=lambda v: v.find == "a"),
     Num("A", "Part included angle", 9.5, "deg", show=lambda v: v.find == "h")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
