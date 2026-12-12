"""
Work with the x and y positions of features measured with a height gauge on a surface plate. Clamp the part to an angle plate, measure the height of every feature, turn the plate through 90° and
measure them all again. List the pairs of readings in the data block.

Then you can:

* make any point the origin, so that all the others are measured from it
* line up the x axis with a second point
* find the distance between two points
* find the pitch circle that passes through three points

Points are numbered from 1 in the order you list them. Use 0 or leave the box blank to skip a step. Each point is also given as a radius and angle from the origin, anticlockwise from the x axis.

### How it works

Ordinary coordinate geometry: the points are moved, then rotated so that the second point has `y = 0`. In the DOS program you clicked on the points with the mouse.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.circles import through


def compute(v, out):
    p = [(atof(r[0]), atof(r[1])) for r in data_rows(v.data) if len(r) > 1]
    n = len(p)
    need(n, "List the x, y readings of at least one point.")
    def pick(i, what):
        need(1 <= i <= n, f"{what}: there is no point {i}. Points are numbered 1 to {n}.")
        return i - 1
    q = p[:]
    if v.org:
        o = p[pick(v.org, "Origin")]
        q = [(x - o[0], y - o[1]) for x, y in p]
        if v.al:
            x, y = q[pick(v.al, "Align")]
            r = math.hypot(x, y)
            need(r > 0, "The alignment point must be different from the origin.")
            q = [((x * a + y * b) / r, (x * b - y * a) / r) for a, b in q]
    elif v.al:
        raise CalcError("Choose a point for the origin before aligning the x axis.")
    out.q, out.circ, out.pair = q, None, None
    if v.d1 and v.d2:
        a, b = q[pick(v.d1, "Distance")], q[pick(v.d2, "Distance")]
        out.main(f"Distance from {v.d1} to {v.d2}", math.dist(a, b))
        out.value("Angle of that line", atan2d(b[1] - a[1], b[0] - a[0]), "deg")
        out.pair = (a, b)
    ids = [int(atof(t)) for t in v.circ.replace(",", " ").split()]
    if ids:
        need(len(ids) == 3 and len(set(ids)) == 3, "Pitch circle: give the numbers of three different points, such as 1, 2, 3.")
        t = [q[pick(i, "Pitch circle")] for i in ids]
        cr = (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) - (t[1][1] - t[0][1]) * (t[2][0] - t[0][0])
        need(abs(cr) > 1e-9, "Those three points lie in a straight line.")
        out.circ = through(*t)
        out.main("Pitch circle radius", out.circ[2])
        out.value("Pitch circle centre", f"{fx(out.circ[0])}, {fx(out.circ[1])}")
    rows = [(i + 1, *p[i], x + 0.0, y + 0.0, math.hypot(x, y), atan2d(round(y, 9), round(x, 9)), dms(atan2d(round(y, 9), round(x, 9)))) for i, (x, y) in enumerate(q)]
    out.table(["Pt", "Read x", "Read y", "x", "y", "Radius", "Angle", "deg min sec"], rows, [0, 3, 3, 3, 3, 3, 4, 0], "Coordinates")


def draw(v, out):
    g = Drawing("Positions of the points")
    xs, ys = [x for x, _ in out.q] + [0], [y for _, y in out.q] + [0]
    if out.circ:
        x, y, r = out.circ
        xs += [x - r, x + r]
        ys += [y - r, y + r]
        g.circle(x, y, r, "", TOOLINK, 1.4, DASH)
        g.cross(x, y)
        g.text(x, y, f"r {fx(out.circ[2], 3)}", dy=18, size=12, color=TOOLINK)
    w = max(max(xs) - min(xs), max(ys) - min(ys), 1e-9) * .08
    g.line(min(xs) - w, 0, max(xs) + w, 0, SOFT, 1.2, arrow="last")
    g.line(0, min(ys) - w, 0, max(ys) + w, SOFT, 1.2, arrow="last")
    g.text(max(xs) + w, 0, "x", dx=10)
    g.text(0, max(ys) + w, "y", dy=-10)
    if out.pair:
        g.line(*out.pair[0], *out.pair[1], DIM, 1.4)
    for i, (x, y) in enumerate(out.q):
        g.dot(x, y, 5, TOOLINK if i + 1 in (v.org, v.al) else INK)
        g.text(x, y, str(i + 1), dx=11, dy=-11, bold=True)
    return g


calc = Calculator(
    "Height-gauge coordinates",
    "Re-reference, align and measure between points read with a height gauge.",
    [Int("org", "Make this point the origin", None, optional=True), Int("al", "Put this point on the x axis", None, optional=True),
     Int("d1", "Distance from point", 1, optional=True), Int("d2", "to point", 2, optional=True), Text("circ", "Pitch circle through points", "1, 2, 3"),
     Data("data", "Readings: x, y", "XYMWK.DAT", height=12)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
