"""
Turn a metal egg on the lathe, as described in Nevil Shute's novel *Trustee from the Toolroom*. Marv
wrote this as a demonstration of turning a shape given by an equation; here the proportions can be
changed as well.

### How it works

The radius at a distance `x` from the middle of an egg of half-length `a` and nominal radius `b` is

`b sqrt( (1 - x²/a²) / (1 - k x) )`

When `k` is zero this is an ellipse, and increasing `k` makes one end blunter. The shape is cut with a
narrow square-ended tool in many small plunges, as in PROFILE and BALLCUT. Behind the egg the stock is
turned down to a stub, one tenth of the stock diameter, so that the egg stays attached until the end.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.turning import schedule, report, draw_profile


def radius(v):
    b = v.ds / 2
    a = v.ratio * b
    def f(x):
        if x < 2 * a:
            z = a - x
            return b * math.sqrt(max(0.0, 1 - z * z / (a * a)) / (1 - v.k * z))
        return 0.1 * b
    return f


def compute(v, out):
    need(v.ds > 0 and v.ratio > 0, "The stock diameter and length ratio must be greater than zero.")
    need(abs(v.k) * v.ratio * v.ds / 2 < 1, "That asymmetry is too large for an egg of this length.")
    out.len = 1.75 * v.ds * v.ratio / 1.5 + 0.125
    out.rows = schedule(radius(v), out.len, v.ds / 2, v.tool, v.step)
    out.value("Length of egg", v.ratio * v.ds, "in", 3)
    report(out, out.rows, v.ds, v.tool, v.step)


def draw(v, out):
    return draw_profile("Egg turned from the bar", out.rows, radius(v), out.len, v.ds / 2, v.tool)


calc = Calculator(
    "Turning an egg",
    "Incremental cutting schedule for an egg shape, after 'Trustee from the Toolroom'.",
    [Num("ds", "Stock diameter", 1.0, "in"), Num("ratio", "Egg length / diameter", 1.5),
     Num("k", "Asymmetry factor", 0.6, help="0 gives an ellipse"),
     Num("tool", "Tool tip width", 0.0625, "in"), Num("step", "Axial cutting step", 0.01, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
