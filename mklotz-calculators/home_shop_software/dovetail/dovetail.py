"""
Measure a dovetail accurately by laying two round pins in its corners and measuring over them (male
slide) or between them (female slide). Working to a pin measurement is far more reliable than trying to
measure the sharp, sloping edges directly.

### How it works

A pin of diameter `D` in a corner of angle `A` sits so that its far side is
`(D/2)(1 + 1/tan(A/2))` from the corner. Twice that is subtracted (male) or added (female) to the
pin measurement to give the width at the base. The width at the other face follows from the height
and `tan A`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(0 < v.angle < 90 and v.pin > 0 and v.h > 0, "The angle must be between 0 and 90 degrees.")
    q, c = 1 + 1 / tand(v.angle / 2), v.h / tand(v.angle)
    if v.kind == "m":
        b = v.x - v.pin * q
        t = b + 2 * c
    else:
        b = v.x + v.pin * q
        t = b - 2 * c
    need(b > 0 and t > 0, "That measurement is too small for this dovetail and these pins.")
    out.main("Width across top of dovetail", t)
    out.main("Width across bottom of dovetail", b)
    out.value("Allowance for pins", v.pin * q)
    if v.pin / 2 * (1 + cosd(v.angle)) > v.h:
        out.warn("The pins touch the dovetail above its face - use smaller pins.")
    out.b, out.t = b, t


def draw(v, out):
    b, t, h, r = out.b, out.t, v.h, v.pin / 2
    off = r / tand(v.angle / 2)
    W = max(b, t, v.x) / 2 + 1.2 * v.pin
    male = v.kind == "m"
    g = Drawing("Male dovetail, pins outside" if male else "Female dovetail, pins inside")
    if male:
        g.poly([(-W, -.5 * h), (W, -.5 * h), (W, 0), (b / 2, 0), (t / 2, h), (-t / 2, h), (-b / 2, 0), (-W, 0)])
        cx = b / 2 + off
        g.dim(-b / 2, 0, b / 2, 0, f"{fx(b)}")
    else:
        g.poly([(-W, -.5 * h), (W, -.5 * h), (W, h), (t / 2, h), (b / 2, 0), (-b / 2, 0), (-t / 2, h), (-W, h)])
        cx = b / 2 - off
        g.dim(-b / 2, 0, b / 2, 0, f"{fx(b)}", -20)
    for s in (1, -1):
        g.circle(s * cx, r, r, TOOL, TOOLINK)
    g.dim(-t / 2, h, t / 2, h, f"{fx(t)}", 16)
    e = cx + r if male else cx - r
    y = h * 1.55
    for s in (1, -1):
        g.line(s * e, r, s * e, y, DIM, .8)
    g.dim(-e, y, e, y, f"pins {fx(v.x)}")
    s = -1 if male else 1
    g.angle(b / 2, 0, 0 if male else 180 - v.angle, v.angle if male else 180, f"{fg(v.angle)}°", 26) if not male else \
        g.angle(-b / 2, 0, 180 - v.angle, 180, f"{fg(v.angle)}°", 30)
    return g


calc = Calculator(
    "Dovetail measurement with pins",
    "True dovetail widths from a measurement over or between round pins.",
    [Choice("kind", "Dovetail", [("m", "Male (measure over pins)"), ("f", "Female (measure between pins)")]),
     Num("angle", "Dovetail angle", 60.0, "deg"), Num("pin", "Pin diameter", 0.375),
     Num("h", "Height or depth of dovetail", 0.5),
     Num("x", "Measurement across or between pins", lambda v: 2.5 if v.kind == "m" else 1.0283)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
