"""
Length of a flat belt that runs round any arrangement of pulleys, including idlers that press on the
outside of the belt.

List the pulleys in **counter-clockwise order around the belt path**, one per line:

`x, y, diameter, flag` - the flag is `1` if the pulley is inside the belt loop and `-1` if it is
outside (an idler).

### How it works

Each straight span is the common tangent of two neighbouring circles: an outside tangent when both
pulleys are on the same side of the belt and a crossed tangent when they are not. The change of
belt direction at each pulley gives its wrap angle, and the belt length is the sum of the spans and
the wrapped arcs. A pulley that comes out with a negative wrap is not touched by the belt, so the
belt may go slack there.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    P = []
    for r in data_rows(v.pulleys):
        need(len(r) >= 3, "Each pulley needs x, y, diameter and flag: " + ", ".join(r))
        P.append((atof(r[0]), atof(r[1]), atof(r[2]), -1 if len(r) > 3 and atof(r[3]) < 0 else 1))
    n = len(P)
    need(n >= 2, "Enter at least two pulleys.")
    span, ang = [], []
    for i in range(n):
        (x, y, d, s), (x2, y2, d2, s2) = P[i], P[(i + 1) % n]
        c = math.hypot(x2 - x, y2 - y)
        need(c > 0 and (d + d2) / 2 <= c, f"Pulleys {i + 1} and {(i + 1) % n + 1} overlap.")
        spz = 0.5 * (d - d2) if s == s2 else 0.5 * (d + d2)
        span.append(math.sqrt(c * c - spz * spz))
        ang.append((math.atan2(y2 - y, x2 - x) + s * asn(spz / c)) % TWOPI)
    rows, total, slack = [], 0.0, []
    for j in range(n):
        x, y, d, s = P[j]
        arc = (s * (ang[j] - ang[j - 1])) % TWOPI
        if arc > PI and span[j] > 0.5 * d * math.tan(0.5 * (TWOPI - arc)):
            arc -= TWOPI
            slack.append(j + 1)
        rows.append((j + 1, x, y, d, "inside" if s > 0 else "outside", arc * DPR, arc * d / 2, span[j]))
        total += arc * d / 2 + span[j]
    out.main("Total belt length", total, places=3)
    out.slack = slack
    if slack:
        out.warn("Negative wrap at pulley " + ", ".join(map(str, slack)) + " - the belt may go slack there.")
    out.table(["No", "x", "y", "Diam", "Side", "Wrap deg", "Wrap length", "Span to next"], rows,
              [0, 3, 3, 3, 0, 1, 3, 3])
    out.P, out.ang = P, ang


def draw(v, out):
    g = Drawing("Belt path")
    n = len(out.P)
    for j, (x, y, d, s) in enumerate(out.P):
        g.circle(x, y, d / 2, PART if s > 0 else TOOL, INK if s > 0 else TOOLINK)
        g.text(x, y, str(j + 1), bold=True)
    for i in range(n):
        x, y, d, s = out.P[i]
        x2, y2, d2, s2 = out.P[(i + 1) % n]
        a = out.ang[i]
        ux, uy = math.sin(a), -math.cos(a)
        g.line(x + s * d / 2 * ux, y + s * d / 2 * uy, x2 + s2 * d2 / 2 * ux, y2 + s2 * d2 / 2 * uy, DIM, 2.4)
        b0, b1 = out.ang[i - 1] - s * PIO2, a - s * PIO2      # direction of contact points
        sweep = (s * (b1 - b0)) % TWOPI
        if i + 1 not in out.slack:
            g.arc(x, y, d / 2, b0 * DPR, (b0 + s * sweep) * DPR, DIM, 2.4)
    g.caption = "Blue = belt.  Shaded orange = outside (idler) pulleys."
    return g


calc = Calculator(
    "Belt length - any number of pulleys",
    "Flat belt length, wrap angles and spans for an arbitrary arrangement of pulleys and idlers.",
    [Data("pulleys", "Pulleys: x, y, diameter, flag", "BELT.DAT",
          help="Counter-clockwise order. flag 1 = inside the belt loop, -1 = outside (idler)")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
