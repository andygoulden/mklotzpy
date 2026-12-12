"""
Slice a cone with a cut parallel to its axis and the piece that comes off is a *conical wedge*. This finds its volume from the size of the cone and the *sagitta* of the piece: its width at the base, measured along a
diameter from the edge to the cut.

A sagitta larger than the radius gives the volume of the larger piece.

### How it works

The volume is the exact integral, with `c = (r - s)/r` and `t = acos(c)`: `h r² (t - 2 c sin t + c³ ln(tan t + 1/c)) / 3`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.curves import wedge


def compute(v, out):
    need(v.d > 0 and v.h > 0, "The diameter and height must be greater than zero.")
    need(0 < v.s <= v.d, "The sagitta must be greater than zero and no more than the cone's diameter.")
    r = v.d / 2
    cone, w = PI * r * r * v.h / 3, wedge(v.h, v.s, r)
    out.main("Volume of conical wedge", w)
    out.value("Volume of complete cone", cone)
    out.value("Wedge volume / cone volume", w / cone)
    out.value("Height of the cut face", v.h * (1 - abs(r - v.s) / r))


def draw(v, out):
    r, h, q = v.d / 2, v.h, v.d / 2 - v.s
    g = Drawing("Side view")
    g.poly([(-r, 0), (r, 0), (0, h)], PART2)
    ht = h * (1 - abs(q) / r)
    g.poly([(q, 0), (r, 0)] + ([(0, h)] if q < 0 else []) + [(q, ht)], TOOL, TOOLINK)
    g.dim(-r, 0, -r, h, fg(h), 14)
    g.line(-r, h, 0, h, DIM, .8)
    g.dim(q, 0, r, 0, fg(v.s), -16)
    b = Drawing("The base from above")
    t = acsd(max(-1, min(1, q / r)))
    b.circle(0, 0, r, PART2)
    b.poly(b.arc_pts(0, 0, r, -t, t), TOOL, TOOLINK)
    b.dim(q, 0, r, 0, f"sagitta {fg(v.s)}", 0)
    b.dim(-r, 0, r, 0, f"ø {fg(v.d)}", -150)
    return [g, b]


calc = Calculator(
    "Conical wedge",
    "Volume of the piece cut from a cone by a plane parallel to its axis.",
    [Num("d", "Cone base diameter", 2.0), Num("h", "Height of cone", 10.0), Num("s", "Sagitta of wedge base", 0.5)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
