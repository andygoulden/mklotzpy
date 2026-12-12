"""
A drilled hole ends in a cone, so a blind hole must go deeper than its nominal depth if the full
diameter is to reach the bottom. This gives the extra depth for the drill's point.

### How it works

Allowance = drill radius / tan(half the point angle). For an ordinary 118° drill this is close to 0.3
of the drill's diameter.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(0 < v.theta <= 180 and v.d > 0, "The point angle must be between 0 and 180 degrees.")
    out.a = 0.5 * v.d / tand(v.theta / 2) if v.theta < 180 else 0.0
    out.main("Allowance for drill tip", out.a, "in")
    out.value("Total depth for the depth of full-size hole", v.depth + out.a, "in")


def draw(v, out):
    r, h, a = v.d / 2, max(v.depth, 0.1 * v.d), out.a
    g = Drawing("Drill point allowance")
    g.poly([(-3 * r, 0), (-r, 0), (-r, -h), (0, -h - a), (r, -h), (r, 0), (3 * r, 0), (3 * r, -h - a - r), (-3 * r, -h - a - r)])
    g.axis(0, 0.3 * r, 0, -h - a - 0.5 * r)
    g.line(-r, -h, r, -h, SOFT, 1, DASH)
    g.dim(-r, 0, r, 0, f"ø {fg(v.d)}", 16)
    g.dim(3 * r, -h, 3 * r, 0, f"{fg(v.depth)}", -16)
    g.dim(3 * r, -h - a, 3 * r, -h, f"allowance {fx(a)}", -16, TOOLINK)
    if v.theta < 180:
        g.angle(0, -h - a, 90 - v.theta / 2, 90 + v.theta / 2, f"{fg(v.theta)}°", 22)
    return g


calc = Calculator(
    "Drill tip allowance",
    "Extra drilling depth for the conical point of a drill.",
    [Num("theta", "Included angle of drill tip", 118.0, "deg"), Num("d", "Drill diameter", 0.5, "in"),
     Num("depth", "Depth of full-diameter hole wanted", 1.0, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
