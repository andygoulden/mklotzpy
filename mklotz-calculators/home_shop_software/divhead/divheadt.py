"""
A complete indexing chart for your own dividing head: the crank turns and holes for every number of
divisions up to the limit you choose. Print it and keep it with the head.

In the table `2 & 18/21` means two full turns plus 18 spaces on the 21-hole circle. Divisions that
your plates cannot produce say what size of plate would be needed.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_head, crank


def compute(v, out):
    need(2 <= v.n <= 5000, "Choose a maximum between 2 and 5000 divisions.")
    ratio, rapid, holes, _ = read_head(v.data)
    out.value("Worm gear ratio", f"{ratio}:1")
    out.value("Hole circles", ", ".join(map(str, holes)))
    rows, bad = [], 0
    for n in range(2, v.n + 1):
        full, ln, ld = crank(ratio, n)
        sol = [f"{h * ln // ld}/{h}" for h in holes if h % ld == 0]
        if ln == 0:
            rows.append((n, f"{full} & 0"))
        elif sol:
            rows.append((n, f"{full} & " + " or ".join(sol)))
        else:
            bad += 1
            rows.append((n, f"needs a plate with a multiple of {ld} holes"))
    out.value("Divisions not possible with these plates", bad)
    out.table(["Divisions", "Turns & holes/circle"], rows, 0)
    out.can = [not r[1].startswith("needs") for r in rows]


def draw(v, out):
    g = Drawing("Which divisions are possible", caption="Shaded = possible with these plates, white = not possible")
    cols = 20
    for i, ok in enumerate(out.can[:600]):
        n = i + 2
        x, y = (n - 1) % cols, -((n - 1) // cols)
        g.rect(x, y, x + .92, y + .92, "#b6d5f8" if ok else HOLE, SOFT, 0.8)
        if len(out.can) <= 260:
            g.text(x + .46, y + .46, n, size=10)
    return g


calc = Calculator(
    "Dividing head - full indexing chart",
    "Table of turns and holes for every number of divisions up to a maximum.",
    [Int("n", "Maximum number of divisions", 50), Data("data", "Worm ratio, rapid index holes, hole circles", "DIVHEAD.DAT")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
