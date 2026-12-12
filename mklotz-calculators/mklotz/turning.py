"""Incremental turning of an arbitrary profile with a square or round ended tool (PROFILE, OGIVE, EGG)."""
import math

from .drawing import Drawing, PART, HOLE, DIM, SOFT, DASH
from .util import need, fg, frange


def schedule(radius, length, stock_r, tool, step, round_tool=False):
    """[(cut number, tool position, depth of cut, resulting diameter)].

    radius(x) gives the part radius at distance x from the end of the stock. The position is that of
    the tool's left-hand edge; each plunge stops as soon as the tool touches the wanted profile.
    """
    need(step > 0 and tool > 0 and stock_r > 0, "Stock, tool width and step must be greater than zero.")
    need(length / step <= 5000, "The step is too small: that would take more than 5000 cuts.")
    rows, rt = [], tool / 2
    for i, c in enumerate(frange(0, length, step), 1):
        if round_tool:                                # (distance of tool point from its left edge, height of its tip)
            pts = [(rt + rt * math.cos(math.radians(a)), rt * math.sin(math.radians(a)) - rt) for a in range(0, 181, 5)]
        else:
            pts = [(0.0, 0.0), (rt, 0.0), (tool, 0.0)]
        r = max(0.0, max((radius(c - dx) if c - dx >= 0 else 0.0) + dy for dx, dy in pts))
        if r < stock_r - 1e-12:
            rows.append((i, c, stock_r - r, 2 * r))
    return rows


def report(out, rows, ds, tool, step, round_tool=False):
    out.value("Stock diameter", ds, places=3)
    out.value("Tool diameter" if round_tool else "Tool width", tool)
    out.value("Axial cutting increment", step, places=3)
    out.value("Number of cuts", len(rows))
    out.text("\nStart with the left side of the tool against the end of the stock.\n"
             "Position = axial feed, Depth = depth of cut from the stock surface.\n"
             "Where cut numbers are missing, the stock does not need cutting.")
    out.table(["Cut", "Position", "Depth", "Diameter"], rows, 3, "Cutting schedule")


def draw_profile(title, rows, radius, length, stock_r, tool, round_tool=False, marks=()):
    g = Drawing(title)
    g.rect(-length * 1.02, -stock_r, 0, stock_r, PART)
    edge = "#e7a37f" if len(rows) < 250 else ""
    for _, c, doc, d in rows:
        for s in (1, -1):
            if round_tool:
                y = d / 2 + tool / 2
                pts = [(x, s * yy) for x, yy in g.arc_pts(-c + tool / 2, y, tool / 2, 180, 360, 14)]
                g.poly([(-c, s * max(y, stock_r))] + pts + [(-c + tool, s * max(y, stock_r))], HOLE, edge, 0.7)
            else:
                g.rect(-c, s * d / 2, min(0.0, -c + tool), s * stock_r, HOLE, edge, 0.7)
    xs = [length * i / 240 for i in range(241)]
    for s in (1, -1):
        g.path([(-x, s * min(radius(x), stock_r * 1.3)) for x in xs], DIM, 2)
        g.line(-length * 1.02, s * stock_r, 0, s * stock_r, SOFT, 1, DASH)
        if marks:
            for x, r in marks:
                g.dot(-x, s * r, 2.5, DIM)
    g.axis(-length * 1.05, 0, length * 0.05, 0)
    g.dim(-length * 1.02, -stock_r, -length * 1.02, stock_r, f"ø {fg(2 * stock_r)}", 14)
    g.caption = "Blue = wanted profile.  Steps = plunge cuts, to be blended afterwards."
    return g
