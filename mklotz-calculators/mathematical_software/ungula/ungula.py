"""
Tip a glass until the water no longer covers the bottom: the shape the water takes is called an *ungula*, from the Latin for hoof. It is also the shape of the piece that a sloping saw cut
takes off the corner of a round bar. This finds its volume.

Measure:

* the diameter of the cylinder
* the height, up the side from the bottom to the top of the water
* the *sagitta* of the base: the distance across the bottom, from the wetted wall to the water's edge

Use the same units for all three and the volume will be in those units cubed.

### How it works

Marv's formula is an exact integral. When the water's edge passes through the middle of the bottom (sagitta = radius), it reduces to `2/3 h r²`. (His notes say this happens when the sagitta equals the diameter. Then the shape is half of a
cylinder, `PI/2 h r²`, which the formula gives correctly.)
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.d > 0 and v.h > 0, "The diameter and height must be greater than zero.")
    need(0 < v.s <= v.d, "The sagitta must be greater than zero and no more than the cylinder's diameter.")
    r = v.d / 2
    p = math.acos(max(-1, min(1, 1 - v.s / r)))
    sp, cp = math.sin(p), math.cos(p)
    vol = v.h * r * r * (3 * sp - 3 * p * cp - sp ** 3) / (3 * (1 - cp))
    out.main("Volume of ungula", vol)
    out.value("Share of a full cylinder that high", 100 * vol / (PI * r * r * v.h), "%", 2)
    out.value("Slope of cut from the base", atand(v.h / v.s), "deg", 3)


def draw(v, out):
    r, h, s = v.d / 2, v.h, v.s
    g = Drawing("Side view")
    g.rect(-r, 0, r, 1.15 * h, PART2)
    g.poly([(r, 0), (r, h), (r - s, 0)], WATER)
    g.dim(r, 0, r, h, f"height {fg(h)}", -16)
    g.dim(r - s, 0, r, 0, f"{fg(s)}", -16)
    g.axis(0, -.05 * h, 0, 1.2 * h)
    b = Drawing("The base from above")
    t = acsd(1 - s / r)
    b.circle(0, 0, r, PART2)
    b.poly(b.arc_pts(0, 0, r, -t, t), WATER)
    b.dim(r - s, 0, r, 0, f"sagitta {fg(s)}", 0)
    b.dim(-r, 0, r, 0, f"ø {fg(v.d)}", -150)
    return [g, b]


calc = Calculator(
    "Ungula (wedge of a cylinder)",
    "Volume of the piece cut from a cylinder by a sloping plane.",
    [Num("d", "Cylinder diameter", 2.0), Num("h", "Height of ungula", 10.0), Num("s", "Sagitta of ungula base", 1.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
