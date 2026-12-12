"""
Cut a ball on the lathe without a ball-turning attachment, by taking many small plunge cuts whose
depths follow a circle. The schedule lists the axial position of a narrow tool and the matching
depth of cut; the remaining steps are blended with a file and abrasive.

### How it works

With the tool starting at the end of the bar and moving along the bed, the ball's radius at a
distance `XF` from its end is `sqrt(R² - (R - XF)²)`, and the depth of cut is the stock radius less
that amount. Positions are chosen either at equal angles round the ball (closer together near the
end, where the curve is steep) or at equal distances along the bed. The table covers one half of the
ball; the other half is a mirror image.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.d > 0 and v.ds > 0, "Diameters must be greater than zero.")
    r, rs = v.d / 2, v.ds / 2
    if v.mode == "angle":
        pos = [(r - r * cosd(t), r * sind(t)) for t in frange(0, 90, v.step)]
    else:
        pos = [(x, math.sqrt(max(0.0, r * r - (x - r) ** 2))) for x in frange(0, r, v.xinc)]
    rows, last = [], None
    for f, y in pos:
        dc = rs - y
        if dc < -1e-12:
            break
        rows.append((len(rows), f, f - last[0] if last else 0.0, dc, dc - last[1] if last else 0.0, 2 * y))
        last = (f, dc)
    if v.ds < v.d:
        out.warn("The stock is smaller than the ball, so the cuts stop where the ball would leave the bar.")
    out.text("XF = position of tool along the bed, YF = depth of cut, WD = work diameter after the cut.\n"
             "DX and DY are the changes since the previous cut.")
    out.table(["N", "XF", "DX", "YF", "DY", "WD"], rows, 3, "Cutting schedule (in)")
    out.rows = rows


def draw(v, out):
    r, rs = v.d / 2, v.ds / 2
    g = Drawing("Incremental cuts (tool works from the right-hand end)")
    X = lambda f: -f
    g.rect(X(0), -rs, X(2.3 * r), rs)
    for s in (1, -1):
        pts = [(X(0), s * rs)]
        for i, (_, f, _, dc, _, wd) in enumerate(out.rows):
            nx = out.rows[i + 1][1] if i + 1 < len(out.rows) else f
            pts += [(X(f), s * wd / 2), (X(nx), s * wd / 2)]
        pts += [(pts[-1][0], s * rs)]
        g.poly(pts, HOLE, TOOLINK, 1.1)
    g.circle(X(r), 0, r, "", DIM, 1.4, DASH)
    g.axis(X(-0.15 * r), 0, X(2.45 * r), 0)
    g.dim(X(2.3 * r), -rs, X(2.3 * r), rs, f"stock {fg(v.ds)}", 18)
    g.dim(X(2 * r), -max(r, rs), X(0), -max(r, rs), f"ball ø {fg(v.d)}", -22)
    return g


calc = Calculator(
    "Ball cutting on the lathe",
    "Incremental cutting schedule for turning a sphere with an ordinary tool.",
    [Num("d", "Sphere diameter", 1.0, "in"), Num("ds", "Stock diameter", lambda v: v.d, "in"),
     Choice("mode", "Step along the ball by", [("angle", "Constant angle"), ("x", "Constant X step")]),
     Num("step", "Angular increment", 5.0, "deg", show=lambda v: v.mode == "angle"),
     Num("xinc", "X increment", 0.02, "in", show=lambda v: v.mode == "x")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
