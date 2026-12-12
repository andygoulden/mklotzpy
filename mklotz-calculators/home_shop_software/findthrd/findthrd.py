"""
Identify a mystery thread. Measure its outside diameter, its pitch, or both, and this searches Andy
Pugh's table of about 400 standard threads, including many obsolete British ones.

### Thread names

ADM Admiralty, BA British Association, BRASS brass thread, BSF British Standard Fine, BSP pipe, CEI cycle,
GAS brass pipe, HOLTZ Holtzapffel, LOEW Löwenherz, M ISO metric, PEND watch pendant, PROG Progress, SPARK
spark plug, THURY Swiss screw thread, UNC / UNF / UNEF Unified coarse / fine / extra fine, WALTH Waltham,
WHIT Whitworth, W.INS Whitworth instrument, WPIPE Whitworth pipe.

The original could search by diameter or by pitch; this version can also use both together, which
usually leaves only one or two candidates. A worn thread measures a little under its nominal size.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def table(v):
    out = []
    for l in data_section(v.data).split("\n"):
        if not l.strip() or l.startswith(";"):
            continue
        f = [atof(x) for x in l[12:].split()]
        if len(f) >= 4:
            out.append((l[:12].strip(), f[0], f[2], f[1], f[3], f[4] if len(f) > 5 else None))
    need(out, "No threads were found in the data.")
    return out


def compute(v, out):
    t = v.tol / 100
    d = v.d if v.du == "in" else v.d / MPI if v.d else None
    p = v.p if v.pu == "tpi" else MPI / v.p if v.p else None
    need(v.d or v.p, "Enter a diameter, a pitch or both.")
    ok = lambda x, y, tol: x is None or (1 - tol) * y <= x <= (1 + tol) * y
    rows = []
    for n, di, tpi, dm, pm, core in table(v):
        if v.d and not ok(v.d, di if v.du == "in" else dm, t):
            continue
        if v.p and not ok(v.p, tpi if v.pu == "tpi" else pm, t):
            continue
        err = (abs(di / d - 1) if d else 0) + (abs(tpi / p - 1) if p else 0)
        rows.append((err, n, di, tpi, dm, pm, fx(core) if core else "-"))
    rows.sort(key=lambda r: r[0])
    out.main("Matching threads", len(rows))
    if not rows:
        out.warn("Nothing matches. Try a larger error allowance.")
    else:
        out.table(["Name", "Diam (in)", "Pitch (tpi)", "Diam (mm)", "Pitch (mm)", "Core dia (in)"], [r[1:] for r in rows],
                  [0, 4, 2, 3, 3, 0], "Best match first")
    out.rows = [r[1:] for r in rows]


def draw(v, out):
    if not out.rows:
        return None
    n, di, tpi, dm, pm, core = out.rows[0]
    g = Drawing(f"Closest match: {n}")
    p, r = 1 / tpi, di / 2
    d = .6 * p
    k = max(4, min(16, round(1.4 * di / p)))
    def side(s, sh):
        return [(x, s * y) for x, y in ((min(max((i + sh) * p / 2, 0), k * p), r if i % 2 else r - d) for i in range(-1, 2 * k + 2))]
    g.poly(side(1, 0) + side(-1, 1)[::-1])
    g.axis(-p, 0, (k + 1) * p, 0)
    g.dim(0, -r, 0, r, f"ø {fx(di)} in / {fx(dm, 2)} mm", 20)
    g.caption = f"{fg(tpi)} threads per inch = {fg(pm)} mm pitch"
    return g


calc = Calculator(
    "Thread identifier",
    "Identify an unknown thread from its diameter and/or pitch, from about 400 standards.",
    [Num("d", "Thread diameter", 0.138, "", optional=True, help="Leave blank to search on pitch alone"),
     Choice("du", "Diameter units", [("in", "inches"), ("mm", "millimetres")]),
     Num("p", "Thread pitch", None, "", optional=True, help="Leave blank to search on diameter alone"),
     Choice("pu", "Pitch units", [("tpi", "threads per inch"), ("mm", "millimetres")]),
     Num("tol", "Allowable error", 1.0, "%"), Data("data", "Thread table", "FINDTHRD.DAT", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
