"""Two-pulley open belt geometry shared by PCD, PULLEY and QBELT."""
import math

from .drawing import Drawing, PART, PART2, DIM
from .util import DPR, PI, asn, fg, fx


def open_belt(d1, d2, sep):
    r1, r2 = d1 / 2, d2 / 2
    eps = r2 - r1
    phi = asn(eps / sep)
    b1, b2 = PI - 2 * phi, PI + 2 * phi
    span = math.sqrt(max(0.0, sep * sep - eps * eps))
    return dict(phi=phi, beta1=b1, beta2=b2, wrap1=r1 * b1, wrap2=r2 * b2, span=span,
                length=2 * span + r1 * b1 + r2 * b2)


def report(out, d1, d2, sep, name1, name2, main=False):
    b = open_belt(d1, d2, sep)
    out.value("Belt length", b["length"], places=3, main=main)
    out.value("Belt span between pulleys", b["span"], places=3)
    for n, d, w, l in ((name1, d1, b["beta1"], b["wrap1"]), (name2, d2, b["beta2"], b["wrap2"])):
        out.heading(n)
        out.value("Diameter", d, places=3)
        out.value("Wrap angle", w * DPR, "deg", 2)
        out.value("Wrap length", l, places=3)


def draw_belt(d1, d2, sep, n1="", n2=""):
    b = open_belt(d1, d2, sep)
    g = Drawing("Open flat belt")
    r1, r2, p = d1 / 2, d2 / 2, b["phi"]
    sx, cx = -math.sin(p), math.cos(p)
    for s in (1, -1):
        g.line(r1 * sx, s * r1 * cx, sep + r2 * sx, s * r2 * cx, DIM, 3)
    a = 90 + p * DPR
    g.circle(0, 0, r1, PART)
    g.circle(sep, 0, r2, PART2)
    g.arc(0, 0, r1, a, 360 - a, DIM, 3)
    g.arc(sep, 0, r2, -a, a, DIM, 3)
    g.axis(-r1 * 1.2, 0, sep + r2 * 1.2, 0)
    low = -max(r1, r2)
    g.line(0, 0, 0, low, DIM, 0.8)
    g.line(sep, 0, sep, low, DIM, 0.8)
    g.dim(0, low, sep, low, f"centres {fx(sep, 3)}", -16)
    g.text(0, r1 * 0.45, f"ø {fg(round(d1, 4))}", size=12)
    g.text(sep, r2 * 0.45, f"ø {fg(round(d2, 4))}", size=12)
    if n1:
        g.text(0, r1, n1, dy=-12, size=11)
        g.text(sep, r2, n2, dy=-12, size=11)
    return g
