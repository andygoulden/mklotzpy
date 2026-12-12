"""
A screw with two slightly different threads, one running in a fixed nut and one in a moving nut, moves
the second nut by only the *difference* of the two pitches per turn. It gives very fine adjustment
and great force using coarse, sturdy threads.

The data block lists every thread you can cut: pitches in threads per inch after a line `tpi`, and
pitches in millimetres after a line `mm`. The program picks the pair that comes closest to the fine
pitch you want, then works out the lengths needed. Type over the two suggested pitches to try others.

### How it works

* movement per turn `= 1/coarse - 1/fine` (with pitches in threads per inch)
* turns needed `= movement wanted / movement per turn`
* each threaded length = nut thickness + turns × pitch
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def threads(v):
    out, mm = [], False
    for l in data_lines(v.data):
        if l.lower().startswith("tpi"): mm = False
        elif l.lower().startswith("mm"): mm = True
        elif atof(l) > 0: out.append(25.4 / atof(l) if mm else atof(l))
    need(len(out) > 1, "Enter at least two thread pitches in the data.")
    return sorted(set(out))


def best(v):
    t = threads(v)
    return min(((abs(1 / (1 / a - 1 / b) - v.pe), a, b) for i, a in enumerate(t) for b in t[i + 1:]),
               key=lambda x: x[0])[1:]


def compute(v, out):
    need(v.pe > 0 and v.pc > 0 and v.pf > 0, "Pitches must be greater than zero.")
    if any(abs(t - v.pe) < 1e-9 for t in threads(v)):
        out.text("You can cut this thread directly with your own screwcutting gear.")
    a, b = best(v)
    out.value("Best coarse thread available", f"{fx(a, 3)} tpi = {fx(25.4 / a, 3)} mm")
    out.value("Best fine thread available", f"{fx(b, 3)} tpi = {fx(25.4 / b, 3)} mm")
    out.value("Effective pitch of that pair", 1 / (1 / a - 1 / b), "tpi", 3)
    pc, pf = sorted((v.pc, v.pf))
    need(pf > pc, "The two threads must have different pitches.")
    pe = 1 / (1 / pc - 1 / pf)
    out.heading("With the threads chosen")
    out.main("Effective pitch", pe, "tpi", 3)
    out.main("Motion for one revolution", 1 / pe, "in", 5)
    n = v.dm * pe
    out.value("Total turns for the desired motion", n, places=3)
    out.value("Minimum length of coarse thread", v.tnc + n / pc, "in", 3)
    out.value("Minimum length of fine thread", v.tnf + n / pf, "in", 3)
    out.value("Maximum distance between nuts", n / pc, "in", 3)
    out.value("Minimum distance between nuts", n / pf, "in", 3)
    out.lc, out.lf, out.pc, out.pf = v.tnc + n / pc, v.tnf + n / pf, pc, pf


def draw(v, out):
    g = Drawing("Differential screw")
    R = 0.16 * (out.lc + out.lf)
    def rod(x0, x1, r, step, fill):
        n = max(4, min(60, int((x1 - x0) / step)))
        s = (x1 - x0) / n
        top = [(x0 + i * s / 2, r if i % 2 else r * .88) for i in range(2 * n + 1)]
        g.poly(top + [(x, -y) for x, y in reversed(top)], fill, INK, 1)
    lc, lf = out.lc, out.lf
    rod(0, lc, R * .55, lc / min(30, lc * out.pc), PART)
    rod(lc, lc + lf, R * .4, lf / min(45, lf * out.pf), PART2)
    for x, t, h, s in ((0.15 * lc, v.tnc, R, "fixed nut\n(coarse)"), (lc + 0.35 * lf, v.tnf, R * .8, "moving nut\n(fine)")):
        t = min(t, 0.6 * (lc if x < lc else lf))
        for k in (1, -1):
            g.rect(x, k * h, x + t, k * (R * .5 if x < lc else R * .36), TOOL, TOOLINK)
        g.text(x + t / 2, h, s, dy=-18, size=11, color=TOOLINK)
    g.axis(-0.03 * lc, 0, (lc + lf) * 1.03, 0)
    g.dim(0, -R, lc, -R, f"{fx(lc, 3)}  @ {fg(out.pc)} tpi", -14)
    g.dim(lc, -R, lc + lf, -R, f"{fx(lf, 3)}  @ {fg(out.pf)} tpi", -14)
    return g


calc = Calculator(
    "Differential screw design",
    "Very fine motion from two ordinary threads of slightly different pitch.",
    [Num("pe", "Desired effective pitch", 100.0, "tpi"),
     Num("pc", "Pitch of coarse thread", lambda v: best(v)[0], "tpi"), Num("pf", "Pitch of fine thread", lambda v: best(v)[1], "tpi"),
     Num("tnc", "Thickness of coarse (fixed) nut", 0.375, "in"), Num("tnf", "Thickness of fine (movable) nut", 0.25, "in"),
     Num("dm", "Desired motion of movable nut", 0.25, "in"),
     Data("data", "Threads you can cut (tpi ... mm ...)", "DIFFTHRD.DAT")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
