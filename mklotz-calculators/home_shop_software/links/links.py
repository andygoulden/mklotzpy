"""
Make tapered links with rounded ends, such as engine valve gear. Drill both holes, put a close-fitting pin
through each, and rest the pins on top of the vice jaws with a shim under the small-end pin. A flat milling
cut then gives one tapered side. Turn the link over and repeat, then round the ends.

### How it works

The tapered side leans by `asin((R2 - R1) / L)`, where `R1` and `R2` are the end radii and `L` is the
distance between holes. The shim is `R2 - R1 + (D2 - D1)/2`, which also allows for the different
hole sizes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.l > abs(v.r2 - v.r1) and min(v.r1, v.r2, v.d1, v.d2) > 0, "The holes are too close together for these radii.")
    if v.d1 / 2 >= v.r1 or v.d2 / 2 >= v.r2:
        out.warn("A hole is as big as the end of the link that it goes through.")
    t = asnd((v.r2 - v.r1) / v.l)
    out.h = v.r2 - v.r1 + (v.d2 - v.d1) / 2
    out.main("Shim under small-end pin", out.h, "in")
    out.value("Angle of tapered side", t, "deg", 2)
    out.value("Included angle of small end", 180 - 2 * t, "deg", 2)
    out.value("Included angle of big end", 180 + 2 * t, "deg", 2)
    out.t = t


def outline(g, v, t, x1, y1, x2, y2):
    """Link outline with the big end at (x2, y2); t = half taper angle."""
    a = atan2d(y2 - y1, x2 - x1)
    return (g.arc_pts(x1, y1, v.r1, a + 90 + t, a + 270 - t) + g.arc_pts(x2, y2, v.r2, a - 90 - t, a + 90 + t))


def draw(v, out):
    g = Drawing("Finished link")
    g.poly(outline(g, v, out.t, 0, 0, v.l, 0))
    g.circle(0, 0, v.d1 / 2, HOLE)
    g.circle(v.l, 0, v.d2 / 2, HOLE)
    m = max(v.r1, v.r2)
    g.axis(-1.6 * v.r1, 0, v.l + 1.4 * v.r2, 0)
    g.dim(0, -m * 1.3, v.l, -m * 1.3, f"{fg(v.l)}", -6)
    g.leader(v.r1 * cosd(130), v.r1 * sind(130), f"R {fg(v.r1)}", -40, -26)
    g.leader(v.l + v.r2 * cosd(50), v.r2 * sind(50), f"R {fg(v.r2)}", 40, -20)
    s = Drawing("Set up on the vice for milling")
    y1, y2 = v.d1 / 2 + out.h, v.d2 / 2
    x2 = math.sqrt(max(0, v.l ** 2 - (y1 - y2) ** 2))
    top = y2 + v.r2
    pts = outline(s, v, out.t, 0, y1, x2, y2)
    s.rect(-3 * v.r1 - .05 * v.l, -.14 * v.l, x2 + 2 * v.r2, 0, PART2)
    s.poly([(-1.5 * v.r1, y1 - 1.2 * v.r2), (x2 + 1.5 * v.r2, y2 - 1.2 * v.r2), (x2 + 1.5 * v.r2, top), (-1.5 * v.r1, top)], PART)
    s.path(pts + pts[:1], DIM, 1, DASH)
    if out.h > 0:
        s.rect(-1.6 * v.d1, 0, 1.6 * v.d1, out.h, TOOL, TOOLINK)
    s.circle(0, y1, v.d1 / 2, "#ffffff")
    s.circle(x2, y2, v.d2 / 2, "#ffffff")
    s.line(-2.5 * v.r1, top, x2 + 2.5 * v.r2, top, TOOLINK, 1.6)
    s.text(x2 / 2, top, "milling cut", dy=-9, size=11, color=TOOLINK)
    s.leader(-1.6 * v.d1, out.h / 2, f"shim {fx(out.h)}", -46, 26, TOOLINK)
    s.text(x2 / 2, -.07 * v.l, "vice jaw", size=11)
    return [g, s]


calc = Calculator(
    "Tapered links",
    "Shim size and angles for milling tapered, round-ended links.",
    [Num("r1", "Small end radius", 0.125, "in"), Num("d1", "Small end hole diameter", 0.125, "in"),
     Num("r2", "Big end radius", 0.1875, "in"), Num("d2", "Big end hole diameter", 0.1875, "in"),
     Num("l", "Distance between hole centres", 1.0, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
