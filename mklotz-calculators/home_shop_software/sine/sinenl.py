"""
"We don't need no steenkin' links." Lay two cylinders of slightly different diameters side by side, touching, and a plate across them
lies at a fixed small angle. Make the larger cylinder from stock you have, and turn the smaller to the size
given here.

### How it works

`d1 / d2 = (1 - sin(angle/2)) / (1 + sin(angle/2))`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.d2 > 0 and 0 < v.ang < 180, "The diameter must be greater than zero and the angle between 0 and 180 degrees.")
    s = sind(v.ang / 2)
    out.d1 = v.d2 * (1 - s) / (1 + s)
    out.main("Diameter of smaller cylinder", out.d1, "in")
    out.value("Distance between centres", (out.d1 + v.d2) / 2, "in")


def draw(v, out):
    g = Drawing("Touching cylinders on a flat surface")
    r1, r2, ang = out.d1 / 2, v.d2 / 2, v.ang
    r = r1 + r2
    x2 = math.sqrt(max(0, r * r - (r2 - r1) ** 2))
    g.rect(-1.8 * r1, -.2 * r2, x2 + 1.8 * r2, 0, PART2)
    g.circle(0, r1, r1)
    g.circle(x2, r2, r2)
    t = lambda x, o: (x * cosd(ang) - (r1 + o) * sind(ang), r1 + x * sind(ang) + (r1 + o) * cosd(ang))
    g.poly([t(-1.6 * r1, 0), t(r + 1.6 * r2, 0), t(r + 1.6 * r2, .2 * r2), t(-1.6 * r1, .2 * r2)], TOOL, TOOLINK)
    g.text(0, r1, f"ø {fx(out.d1)}", size=12, bold=True)
    g.text(x2, r2, f"ø {fg(v.d2)}", size=12)
    g.caption = f"The plate lies at {fg(ang)}°"
    return g


calc = Calculator(
    "Sine bar from two touching cylinders",
    "Diameter of a smaller cylinder that sets a small angle beside a larger one.",
    [Num("d2", "Diameter of larger cylinder", 0.75, "in"), Num("ang", "Desired angle", 1.5, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
