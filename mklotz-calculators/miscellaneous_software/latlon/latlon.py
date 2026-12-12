"""
The shortest distance between two places on Earth, and the compass direction of each from the other, from their latitudes and longitudes.

Latitude is positive north of the equator and longitude is positive *east* of Greenwich. Enter south and west as negative numbers.

The directions are from true north, not magnetic north, and are only the direction in which to *start*: along a great circle the heading changes as you go.

### How it works

Spherical trigonometry on a globe of radius 6371 km. Because the real Earth is slightly flattened, the distance can be out by up to about 0.5%.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def bearing(a, b, c, d):
    x = sind(d - b) * cosd(c)
    y = cosd(a) * sind(c) - sind(a) * cosd(c) * cosd(d - b)
    return atan2d(x, y) % 360 if abs(x) + abs(y) > 1e-12 else 0.0


def compute(v, out):
    need(abs(v.lat1) <= 90 and abs(v.lat2) <= 90, "Latitude must be between -90 and 90 degrees.")
    need(abs(v.lon1) <= 360 and abs(v.lon2) <= 360, "Longitude must be between -180 and 180 degrees.")
    a, b, c, d = v.lat1, v.lon1, v.lat2, v.lon2
    h = sind((c - a) / 2) ** 2 + cosd(a) * cosd(c) * sind((d - b) / 2) ** 2
    phi = 2 * asnd(math.sqrt(min(1, h)))
    km = 6371.0 * phi * RPD
    out.main("Great-circle distance", f"{km:,.2f} km  =  {km / 1.609344:,.2f} miles")
    out.value("", f"{km / 1.852:,.2f} nautical miles")
    out.value("Angle between them at the Earth's centre", phi, "deg", 2)
    out.main("Direction of point 2 from point 1", bearing(a, b, c, d), "deg", 2)
    out.main("Direction of point 1 from point 2", bearing(c, d, a, b), "deg", 2)
    out.phi = phi


def draw(v, out):
    g = Drawing("The route on the globe")
    vec = lambda la, lo: (cosd(la) * cosd(lo), cosd(la) * sind(lo), sind(la))
    p, q = vec(v.lat1, v.lon1), vec(v.lat2, v.lon2)
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    m = [x + y for x, y in zip(p, q)]
    L = math.sqrt(dot(m, m))
    la, lo = (asnd(m[2] / L), atan2d(m[1], m[0])) if L > 1e-6 else (v.lat1, v.lon1)
    la = max(-60, min(60, la))
    w = vec(la, lo)
    u = (-sind(lo), cosd(lo), 0.0)
    t = (-sind(la) * cosd(lo), -sind(la) * sind(lo), cosd(la))
    view = lambda a: (dot(a, u), dot(a, t))
    g.circle(0, 0, 1, WATER, SOFT, 1.2)
    def curve(pts, col, wid):
        run = []
        for a in pts + [None]:
            if a is not None and dot(a, w) > 0:
                run.append(view(a))
            else:
                if len(run) > 1:
                    g.path(run, col, wid)
                run = []
    for x in range(-75, 90, 15):
        curve([vec(x, y) for y in range(0, 361, 5)], "#7fa6b8" if x == 0 else "#b4cfdb", 1.4 if x == 0 else .8)
    for y in range(0, 360, 15):
        curve([vec(x, y) for x in range(-90, 91, 5)], "#7fa6b8" if y == 0 else "#b4cfdb", 1.4 if y == 0 else .8)
    s = out.phi * RPD
    if 1e-9 < s < PI - 1e-6:
        curve([tuple((math.sin(s * (1 - i / 80)) * a + math.sin(s * i / 80) * b) / math.sin(s) for a, b in zip(p, q)) for i in range(81)], TOOLINK, 3)
    for i, a in ((1, p), (2, q)):
        x, y = view(a)
        if dot(a, w) > -1e-9:
            g.dot(x, y, 5, TOOLINK)
            g.text(x, y, str(i), dx=12, dy=-12, bold=True, size=14)
    g.caption = "Darker grid lines: the equator and the Greenwich meridian"
    return g


calc = Calculator(
    "Great-circle distance",
    "Distance and direction between two places from latitude and longitude.",
    [Num("lat1", "Latitude of first point", 33.7775436, "deg"), Num("lon1", "Longitude of first point", -118.3769558, "deg"),
     Num("lat2", "Latitude of second point", 51.5, "deg"), Num("lon2", "Longitude of second point", 0.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
