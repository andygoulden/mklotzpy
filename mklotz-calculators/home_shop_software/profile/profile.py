"""
Turn any shape you can draw, without a CNC lathe, by a series of small plunge cuts with a narrow tool. Blend the
steps away with a file.

In the data block, list the shape as pairs of `x, radius`, starting at the end of the stock (`x = 0`). The points
need not be evenly spaced. A line such as `sseg=0,6` fits a smooth curve (a cubic spline) through points
0 to 6; elsewhere the points are joined with straight lines. Points are counted from zero.

`scalex` and `scaler` multiply the figures, so you can measure an enlarged drawing in any units. If you listed
diameters instead of radii, halve the radius scale. The default data is a tiny tool handle. A second example,
with straight lines only, is in `PROFILE1.DAT` - press *Open* to load it.

### How it works

At each step the tool stops at the largest radius of the profile under its tip, so it never cuts into the finished
shape.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.curves import spline
from mklotz.turning import schedule, report, draw_profile


def parse(text):
    par, pts, segs = {}, [], []
    for l in data_lines(text):
        if "=" in l:
            k, val = (x.strip() for x in l.split("=", 1))
            if k == "sseg":
                a, b = val.split(",")[:2]
                segs.append((int(atof(a)), int(atof(b))))
            else:
                par[k] = atof(val)
        elif "," in l:
            a, b = l.split(",")[:2]
            pts.append((atof(a), atof(b)))
    need(len(pts) >= 2, "The data needs at least two x, radius points.")
    return par, sorted(pts), segs


def profile(v):
    _, pts, segs = parse(v.data)
    pts = [(x * v.scalex, r * v.scaler) for x, r in pts]
    curves = []
    for a, b in segs:
        need(0 <= a < b < len(pts), f"The smooth section {a},{b} is outside the list of points (0 to {len(pts) - 1}).")
        if b - a >= 2:
            curves.append((pts[a][0], pts[b][0], spline(pts[a:b + 1])))
    def f(x):
        for a, b, s in curves:
            if a <= x <= b:
                return max(0.0, s(x))
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if x <= x2:
                return y1 + (y2 - y1) * (x - x1) / (x2 - x1) if x2 > x1 else max(y1, y2)
        return pts[-1][1]
    return f, pts


def compute(v, out):
    f, pts = profile(v)
    need(v.scalex > 0 and v.scaler > 0, "The scale factors must be greater than zero.")
    rnd = v.shape == "0"
    out.rows = schedule(f, pts[-1][0], v.ds / 2, v.tool, v.step, rnd)
    out.value("Length of profile", pts[-1][0], places=4)
    report(out, out.rows, v.ds, v.tool, v.step, rnd)
    if max(r for _, r in pts) > v.ds / 2 + 1e-9:
        out.warn("Part of the profile is larger than the stock.")


def draw(v, out):
    f, pts = profile(v)
    return draw_profile("Profile", out.rows, f, pts[-1][0], v.ds / 2, v.tool, v.shape == "0", pts)


def default(key, other):
    return lambda v: parse(v.data)[0].get(key, other)


calc = Calculator(
    "Turning any profile",
    "Incremental cutting schedule for a shape given as a list of points.",
    [Num("ds", "Stock diameter", default("ds", 1.0)),
     Choice("shape", "Tool tip", [("1", "Square"), ("0", "Round")], lambda v: str(int(parse(v.data)[0].get("toolt", 1)))),
     Num("tool", "Tool tip width or diameter", default("wt", .05)), Num("step", "Axial cutting step", default("dxd", .05)),
     Num("scalex", "Scale for x", default("scalex", 1.0)), Num("scaler", "Scale for radius", default("scaler", 1.0)),
     Data("data", "Profile points: x, radius", "PROFILE.DAT", height=14)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
