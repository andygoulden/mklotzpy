"""
Measure the pitch diameter of a 60° thread with three wires and a micrometer.

Two wires sit in adjacent grooves on one side of the thread and the third wire sits in the groove
opposite. The micrometer reading over the wires (MOW) is then converted to the pitch diameter, or
the other way round so that you know what reading to aim for while cutting the thread.

### How it works

* Best wire size, the one that touches the flanks exactly on the pitch line: `W = P / (2 cos 30°)`
* `MOW = E - P / (2 tan 30°) + W (1 + 1/sin 30° + B² cos 30° / (2 tan 30°))`, where `E` is the pitch
  diameter and `B = P × starts / (π E)` is the tangent of the thread's lead angle.
* The pitch diameter suggested as a default assumes a `P/8` flat on the crest of the thread.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


K = {"i": 1.0, "m": MPI}


def pitch_in(v):
    need(v.pitch > 0, "The pitch must be greater than zero.")
    return v.pitch / MPI if v.units == "m" else 1 / v.pitch


def nominal_pd(v):
    return v.major / K[v.units] - 2 * (3 / 16) * pitch_in(v) / tand(30)


def over_wires(p, starts, w, e):
    """Amount by which the measurement over wires exceeds the pitch diameter (inches)."""
    b = p * starts / (PI * e)
    return -0.5 * p / tand(30) + w * (1 + 1 / sind(30) + 0.5 * b * b * cosd(30) / tand(30))


def default_mow(v):
    e = nominal_pd(v)
    return (e + over_wires(pitch_in(v), v.starts, v.wire / K[v.units], e)) * K[v.units]


def compute(v, out):
    k, p = K[v.units], pitch_in(v)
    best = 0.5 * p / cosd(30)
    w, z = v.wire / k, (3 / 16) * p / tand(30)
    out.value("Best wire diameter", best * MPI, "mm")
    out.value("", best, "in")
    if v.solve == "mow":
        need(v.pd > 0, "The pitch diameter must be greater than zero.")
        e = v.pd / k
        m = e + over_wires(p, v.starts, w, e)
        out.main("Measurement over wires", m * MPI, "mm")
        out.main("", m, "in")
    else:
        m = v.mow / k
        e = m - over_wires(p, v.starts, w, nominal_pd(v))
        out.main("Pitch diameter", e * MPI, "mm")
        out.main("", e, "in")
    out.value("Major diameter less pitch diameter (P/8 crest flat)", 2 * z, "in")
    half = p / 8 / cosd(30)
    contact = w / 2 * cosd(30)
    if not p / 16 < contact < 7 * p / 16:
        out.warn("This wire is too small or too large to touch the flanks of the thread properly.")
    out.p, out.w, out.e, out.m = p, w, e, m


def draw(v, out):
    p, w, e, m, k = out.p, out.w, out.e, out.m, K[v.units]
    q = tand(30)
    crest, root = e / 2 + 3 / 16 * p / q, e / 2 - 0.125 * p / q
    n = int(max(4, min(14, round(1.1 * e / p))))
    def edge(s, shift):
        pts = []
        for i in range(-1, n + 2):
            x = (i + shift) * p
            pts += [(x - 7 / 16 * p, root), (x - p / 16, crest), (x + p / 16, crest), (x + 7 / 16 * p, root)]
        xa, xb = 0, n * p
        return [(x, s * y) for x, y in pts if xa <= x <= xb]
    top, bot = edge(1, 0), edge(-1, 0.5)
    g = Drawing("Three wires on a 60° thread")
    g.poly(top + bot[::-1])
    g.axis(-0.5 * p, 0, (n + 0.5) * p, 0)
    c = m / 2 - w / 2
    mid = n // 2
    for x, s in (((mid - .5) * p, 1), ((mid + .5) * p, 1), (mid * p, -1)):
        g.circle(x, s * c, w / 2, TOOL, TOOLINK)
    u = " mm" if v.units == "m" else " in"
    xr = (n + 0.4) * p
    g.line(mid * p, m / 2, xr, m / 2, DIM, 0.8)
    g.line(mid * p, -m / 2, xr, -m / 2, DIM, 0.8)
    g.dim(xr, -m / 2, xr, m / 2, f"over wires {fx(m * k)}{u}", -14)
    g.dim(0, -e / 2, 0, e / 2, f"pitch dia {fx(e * k)}{u}", 18)
    g.leader((mid - .5) * p, m / 2, f"wire ø {fx(w * k)}{u}", -36, -20)
    return g


calc = Calculator(
    "Three-wire thread measurement",
    "Best wire size, and measurement over wires to or from pitch diameter, for 60° threads.",
    [Choice("units", "Thread system", [("i", "Imperial"), ("m", "Metric")], "i"),
     Num("pitch", "Thread pitch", lambda v: 1.0 if v.units == "m" else 20.0, "mm or tpi"),
     Num("starts", "Number of starts", 1, help="Most common threads are single start"),
     Num("major", "Major diameter of thread", lambda v: 6.0 if v.units == "m" else 0.25, "mm or in"),
     Num("wire", "Wire diameter used", lambda v: 0.5 * pitch_in(v) / cosd(30) * K[v.units], "mm or in", places=4),
     Choice("solve", "Find", [("mow", "Measurement over wires"), ("pd", "Pitch diameter")], "mow"),
     Num("pd", "Pitch diameter of thread", lambda v: nominal_pd(v) * K[v.units], "mm or in", places=4,
         show=lambda v: v.solve == "mow"),
     Num("mow", "Measurement over wires", default_mow, "mm or in", places=4, show=lambda v: v.solve == "pd")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
