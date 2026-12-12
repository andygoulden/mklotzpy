"""
How much larger or smaller than its hole should a shaft be? Choose the kind of fit and the nominal size.
The figures come from Tubal Cain's *Model Engineer's Handbook* and are intended for model and general
workshop use.

The data block lists each fit as `name, constant, allowance`, with the constant in thousandths of an inch
and the allowance in thousandths per inch of diameter.

### How it works

Bore or ream the hole to its exact nominal size, then make the shaft
`nominal + (allowance × nominal + constant) / 1000`. Positive values give interference (the shaft is
bigger than the hole) and negative values give clearance.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def fits(v):
    return [(r[0], atof(r[1]), atof(r[2])) for r in data_rows(v.data) if len(r) > 2]


def compute(v, out):
    f = fits(v)
    need(f, "No fits were found in the data.")
    need(v.d > 0, "The diameter must be greater than zero.")
    name, c, a = f[int(v.fit)]
    diff = (a * v.d + c) / 1000
    out.main(f"Shaft diameter for {name} fit", v.d + diff, "in", 5)
    out.value("Hole diameter", v.d, "in", 5)
    out.value("Interference" if diff > 0 else "Clearance", abs(diff) * 1000, "thousandths", 2)
    out.table(["Fit", "Shaft (in)", "Shaft - hole (thou)"], [(n, v.d + (al * v.d + co) / 1000, f"{al * v.d + co:+.2f}") for n, co, al in f],
              [0, 5, 0], "All fits at this size")
    out.diff = diff


def draw(v, out):
    g = Drawing("Shaft in hole", caption="Difference in size greatly exaggerated")
    r = 1.0
    s = r + max(-.16, min(.10, out.diff / v.d * 40)) if abs(out.diff) > 1e-9 else r
    g.rect(-1.8, -1.6, 1.8, 1.6)
    g.circle(0, 0, r, HOLE)
    g.circle(0, 0, s, TOOL if s > r else PART2, TOOLINK if s > r else INK)
    if s > r:
        g.circle(0, 0, r, "", INK, 1, DASH)
    g.cross(0, 0)
    g.leader(r * cosd(150), r * sind(150), f"hole ø {fx(v.d, 5)}", -110, -30)
    g.leader(s * cosd(-30), s * sind(-30), f"shaft ø {fx(v.d + out.diff, 5)}", 110, 40, TOOLINK)
    return g


calc = Calculator(
    "Shaft and hole fits",
    "Shaft size for anything from a shrink fit to a large clearance.",
    [Choice("fit", "Fit desired", lambda v: [(str(i), f[0]) for i, f in enumerate(fits(v))], "3"),
     Num("d", "Nominal diameter of shaft", 1.0, "in"), Data("data", "Fits: name, constant, allowance", "FITS.DAT", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
