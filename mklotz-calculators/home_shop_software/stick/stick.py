"""
Cutting metric threads on a lathe with an inch leadscrew (or the reverse) normally means leaving the half-nuts engaged and reversing the
lathe for every pass, because the threading dial does not work. Peter Lott's trick, from *Machinist's Workshop*, June 2001, is to open the half-nuts, move the
carriage right by one particular distance and close them again. Cut a stick to that length and use it as a gauge.

### How it works

The distance must be a whole number of leadscrew threads *and* a whole number of the threads being cut. This finds the smallest
such distance. Any multiple of it works too.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from fractions import Fraction


def compute(v, out):
    need(v.lead > 0 and v.thread > 0, "The pitches must be greater than zero.")
    exact = lambda x: Fraction(x).limit_denominator(100000)
    a = exact(v.lead) if v.ltype == "i" else Fraction(254, 10) / exact(v.lead)          # leadscrew threads per inch
    b = exact(v.thread) if v.ttype == "i" else Fraction(254, 10) / exact(v.thread)      # work threads per inch
    k = (b / a).denominator
    d = Fraction(k) / a
    need(d < 10000, "These two pitches have no practical common distance.")
    out.d, out.a, out.b = float(d), float(a), float(b)
    out.main("Move carriage to the right", out.d, "in", 3)
    out.main("", float(d) * MPI, "mm", 3)
    out.value("Leadscrew threads in that distance", k)
    out.value("Threads being cut in that distance", int(b * d))
    out.table(["Multiple", "Distance (in)", "Distance (mm)"], [(i, out.d * i, out.d * i * MPI) for i in range(1, 6)], [0, 3, 3], "Other distances that work")


def draw(v, out):
    g = Drawing("Where the two threads line up again", equal=False)
    d = out.d
    show = d
    na, nb = round(out.a * d), round(out.b * d)
    if max(na, nb) > 120:
        show = 120 / max(out.a, out.b)
        g.caption = f"First part of {fx(d, 3)} in shown: the next match is further on"
    for y, f, n, c in ((1.2, out.a, "leadscrew", INK), (0, out.b, "work", DIM)):
        g.rect(0, y, show, y + .8, PART2 if y else PART, SOFT, 1)
        for i in range(int(show * f + 1e-6) + 1):
            hit = i == 0 or abs(i / f - d) < 1e-9
            g.line(i / f, y, i / f, y + .8, TOOLINK if hit else c, 3 if hit else 1)
        g.text(0, y + .4, n, dx=-10, anchor="e", size=12)
    if show == d:
        g.dim(0, 2.0, d, 2.0, f"{fx(d, 3)} in", 14)
    return g


PITCH = [("i", "Inch (threads per inch)"), ("m", "Metric (mm pitch)")]
calc = Calculator(
    "Thread chasing offset",
    "How far to move the carriage to pick up a thread without a threading dial.",
    [Choice("ltype", "Leadscrew", PITCH), Num("lead", "Leadscrew pitch", lambda v: 10.0 if v.ltype == "i" else 4.0, "tpi or mm"),
     Choice("ttype", "Thread being cut", PITCH, "m"), Num("thread", "Pitch of thread being cut", lambda v: 15.0 if v.ttype == "i" else 4.0, "tpi or mm")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
