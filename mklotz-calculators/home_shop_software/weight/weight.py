"""
Work out the weight of a part from its shape, size and material. There are sixteen shapes, or you can enter a volume you already know.

For a part made of several shapes, calculate each piece in turn. Set *how many* of each there are, and type the total so far into *weight
carried forward* when you move on to the next. A tank, for example, is one pipe plus two short cylinders for its ends.

The data block lists about 400 materials as `name, density` in pounds per cubic inch. Choose *Other* to type in a density.

### How it works

`weight = volume × density`. Densities vary from batch to batch, so expect an answer within a few percent.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.curves import wedge

U = {"in": 1.0, "ft": 1728.0, "mm": 1 / 25.4 ** 3, "cm": 1 / 2.54 ** 3}
F = {                                            # key: (title, [(field, label, default)])
    "box": ("Rectangular solid", [("x", "Length", 12.0), ("y", "Width", 12.0), ("z", "Height", 12.0)]),
    "cyl": ("Cylinder", [("d", "Diameter", 1.0), ("h", "Length", 12.0)]),
    "pipe": ("Pipe", [("d", "Outside diameter", 1.5), ("d2", "Inside diameter", 1.0), ("h", "Length", 12.0)]),
    "hex": ("Hexagonal bar", [("d", "Size across flats", 1.0), ("h", "Length", 12.0)]),
    "pyr": ("Square pyramid", [("d", "Length of base side", 1.0), ("h", "Height", 12.0)]),
    "cone": ("Cone", [("d", "Diameter of base", 1.0), ("h", "Height", 12.0)]),
    "frus": ("Frustum of a cone", [("d", "Larger diameter", 2.0), ("d2", "Smaller diameter", 1.0), ("h", "Height", 12.0)]),
    "sph": ("Sphere", [("d", "Diameter", 1.0)]),
    "ann": ("Washer", [("d", "Outside diameter", 1.0), ("d2", "Hole diameter", 0.5), ("h", "Thickness", 0.1)]),
    "poly": ("Regular polygon bar", [("n", "Number of sides", 6), ("d", "Across flats (odd sides: flat to corner)", 1.0), ("h", "Length", 12.0)]),
    "cap": ("Spherical cap", [("d", "Diameter of sphere", 1.0), ("h", "Height of cap", 0.5)]),
    "stein": ("Two crossed cylinders (common part)", [("d", "Diameter of cylinders", 1.0)]),
    "torus": ("Torus (ring)", [("d2", "Diameter of cross section", 1.5), ("d", "Outside diameter", 6.5)]),
    "shell": ("Hemispherical shell", [("d", "Outside diameter", 3.0), ("d2", "Inside diameter", 1.0)]),
    "ogive": ("Tangent ogive", [("d", "Diameter of base", 2.0), ("h", "Length", 5.0)]),
    "wedge": ("Slice of a cone", [("d", "Diameter of base", 2.0), ("h", "Height", 10.0), ("s", "Width of slice at base", 0.5)]),
    "vol": ("Known volume", [("vol", "Volume", 1728.0)])}


def volume(v):
    k, d, d2, h = v.shape, v.get("d"), v.get("d2"), v.get("h")
    for f, lab, _ in F[k][1]:
        need(v[f] > 0 or f == "d2", f"{lab} must be greater than zero.")
    if k in ("pipe", "frus", "ann", "shell"):
        need(0 <= d2 <= d, "The second diameter cannot be larger than the first.")
    if k == "box": return v.x * v.y * v.z
    if k == "cyl": return PI * d * d * h / 4
    if k in ("pipe", "ann"): return PI * (d * d - d2 * d2) * h / 4
    if k == "hex": return 1.5 * d * d * h * tand(30)
    if k == "pyr": return d * d * h / 3
    if k == "cone": return PI * d * d * h / 12
    if k == "frus": return PI * (d * d + d * d2 + d2 * d2) * h / 12
    if k == "sph": return PI * d ** 3 / 6
    if k == "poly":
        need(v.n >= 3, "A polygon needs at least three sides.")
        r = polyr(v)
        return r * r * sind(180 / v.n) * cosd(180 / v.n) * v.n * h
    if k == "cap":
        need(h <= d, "The cap cannot be higher than the sphere.")
        return PI * h * h * (1.5 * d - h) / 3
    if k == "stein": return 2 * d ** 3 / 3
    if k == "torus":
        need(0 < d2 <= d / 2, "The cross section cannot be more than half the outside diameter.")
        return PI * PI / 4 * (d - d2) * d2 * d2
    if k == "shell": return PI / 12 * (d ** 3 - d2 ** 3)
    if k == "ogive":
        need(h >= d / 2, "An ogive must be at least half as long as its diameter.")
        c = h / d
        p, m = d * (c * c + .25), d * (c * c - .25)
        return PI * ((p * p + m * m) * h - h ** 3 / 3 - m * (h * math.sqrt(p * p - h * h) + p * p * math.asin(h / p)))
    if k == "wedge":
        need(v.s <= d, "The slice cannot be wider than the cone.")
        return wedge(h, v.s, d / 2)
    return v.vol


def polyr(v):
    c = cosd(180 / v.n)
    return v.d / (1 + c) if v.n % 2 else v.d / (2 * c)


def mats(v):
    rows = [(r[0], atof(r[1])) for r in data_rows(v.data) if len(r) > 1]
    return sorted(rows, key=lambda r: r[0].lower())


def compute(v, out):
    rho = v.rho if v.mat == "other" else mats(v)[int(v.mat)][1]
    need(rho > 0, "The density must be greater than zero.")
    vol = volume(v)
    w = rho * vol * U[v.units]
    kg = lambda x: f"{fg(x, 4)} lb  =  {fg(x / 2.20462, 4)} kg"
    out.main("Weight", kg(w))
    if w < 1:
        out.value("", f"{fg(w * 16, 4)} oz  =  {fg(w * 453.592, 4)} g")
    out.value("Volume", vol, f"{v.units}³")
    out.value("Density", f"{fx(rho)} lb/in³  =  {fx(rho / .036127)} g/cm³")
    if v.count != 1 or v.prev:
        out.main(f"Total: {fg(v.count)} of these" + (" + weight carried forward" if v.prev else ""), kg(v.count * w + v.prev))


def draw(v, out):
    k = v.shape
    if k == "vol":
        return None
    d, d2, h = v.get("d"), v.get("d2"), v.get("h")
    a, b = Drawing(F[k][0]), Drawing("End view")
    r = (d or 0) / 2
    def side(pts, x0=0.0):
        a.poly(pts)
        a.axis(min(p[0] for p in pts) - .06 * h, x0, max(p[0] for p in pts) + .06 * h, x0)
        a.dim(0, min(p[1] for p in pts), h, min(p[1] for p in pts), fg(h), -14)
    if k == "box":
        c, s = .42, .30
        x, y, z = v.x, v.y, v.z
        a.poly([(0, 0), (x, 0), (x, z), (0, z)])
        a.poly([(0, z), (x, z), (x + c * y, z + s * y), (c * y, z + s * y)], PART2)
        a.poly([(x, 0), (x + c * y, s * y), (x + c * y, z + s * y), (x, z)], "#b7c1cb")
        a.dim(0, 0, x, 0, fg(x), -14)
        a.dim(0, 0, 0, z, fg(z), 14)
        a.dim(x, 0, x + c * y, s * y, fg(y), -14)
        return a
    if k in ("cyl", "pipe", "ann"):
        side([(0, -r), (h, -r), (h, r), (0, r)])
        b.circle(0, 0, r)
        if k != "cyl":
            for s in (1, -1):
                a.line(0, s * d2 / 2, h, s * d2 / 2, SOFT, 1, DASH)
            b.circle(0, 0, d2 / 2, HOLE)
            if d2: b.dim(-d2 / 2, 0, d2 / 2, 0, fg(d2))
        b.dim(-r, 0, r, 0, fg(d), -(130))
    elif k in ("hex", "poly"):
        n = 6 if k == "hex" else v.n
        R = r / cosd(30) if k == "hex" else polyr(v)
        pts = [(R * cosd(-90 + 180 / n + 360 / n * i), R * sind(-90 + 180 / n + 360 / n * i)) for i in range(n)]
        lo, hi = min(p[1] for p in pts), max(p[1] for p in pts)
        side([(0, lo), (h, lo), (h, hi), (0, hi)])
        b.poly(pts)
        x = max(p[0] for p in pts) * 1.15
        b.dim(x, lo, x, hi, fg(d), -8)
    elif k in ("cone", "pyr", "frus"):
        e = d2 / 2 if k == "frus" else 0
        side([(0, -r), (h, -e), (h, e), (0, r)])
        a.dim(0, -r, 0, r, fg(d), 14)
        if k == "pyr":
            b.rect(-r, -r, r, r)
            b.line(-r, -r, r, r); b.line(-r, r, r, -r)
        else:
            b.circle(0, 0, r)
            if e: b.circle(0, 0, e, PART2); a.dim(h, -e, h, e, fg(d2), -14)
            else: b.dot(0, 0, 3)
    elif k == "sph":
        a.circle(0, 0, r)
        a.arc(0, 0, r, 180, 360, SOFT, 1)
        a.dim(-r, 0, r, 0, fg(d))
        return a
    elif k == "cap":
        t = acsd(max(-1, min(1, (r - h) / r)))
        a.circle(0, 0, r, "", SOFT, 1, DASH)
        a.poly(a.arc_pts(0, 0, r, 90 - t, 90 + t))
        a.dim(r * 1.1, r - h, r * 1.1, r, fg(h), -6)
        a.dim(-r, -r, r, -r, fg(d), -12)
        return a
    elif k == "stein":
        a.rect(-2 * r, -r, 2 * r, r, PART2)
        a.rect(-r, -2 * r, r, 2 * r, PART2)
        a.rect(-r, -r, r, r)
        a.line(-r, -r, r, r); a.line(-r, r, r, -r)
        a.dim(-2 * r, -r, -2 * r, r, fg(d), 14)
        a.caption = "The darker middle part is what is weighed"
        return a
    elif k == "torus":
        a.circle(0, 0, r)
        a.circle(0, 0, r - d2, HOLE)
        a.circle(0, 0, r - d2 / 2, "", SOFT, 1, CENTRE)
        a.dim(-r, 0, r, 0, fg(d), -150)
        a.dim(r - d2, 0, r, 0, fg(d2), 0)
        return a
    elif k == "shell":
        a.poly(a.arc_pts(0, 0, r, 0, 180) + a.arc_pts(0, 0, d2 / 2, 180, 0))
        a.dim(-r, 0, r, 0, fg(d), -34)
        a.dim(-d2 / 2, 0, d2 / 2, 0, fg(d2), -12)
        return a
    elif k == "ogive":
        c = h / d
        p, m = d * (c * c + .25), d * (c * c - .25)
        e = [(h * i / 40, math.sqrt(max(0, p * p - (h * i / 40) ** 2)) - m) for i in range(41)]
        side(e + [(x, -y) for x, y in reversed(e)])
        a.dim(0, -r, 0, r, fg(d), 14)
        return a
    elif k == "wedge":
        q = r - v.s
        a.path([(0, -r), (h, 0), (0, r)], SOFT, 1, DASH)
        ht = h * (1 - abs(q) / r)
        a.poly([(0, q), (ht, q)] + ([(h, 0)] if q < 0 else []) + [(0, r)])
        a.dim(0, -r, h, -r, fg(h), -14)
        t = acsd(max(-1, min(1, q / r)))
        b.circle(0, 0, r, "", SOFT, 1, DASH)
        b.poly(b.arc_pts(0, 0, r, 90 - t, 90 + t))
        b.dim(1.15 * r, q, 1.15 * r, r, fg(v.s), -4)
        b.dim(-r, -r, r, -r, fg(d), -12)
    return [a, b]


def has(name):
    return lambda v: any(f == name for f, *_ in F[v.shape][1])


def label(name):
    return lambda v: next((l for f, l, _ in F[v.shape][1] if f == name), name)


def start(name):
    return lambda v: next((x for f, _, x in F[v.shape][1] if f == name), 1.0)


calc = Calculator(
    "Weight of a part",
    "Weight and volume of sixteen shapes in about 400 materials.",
    [Choice("mat", "Material", lambda v: [(str(i), m[0]) for i, m in enumerate(mats(v))] + [("other", "Other (type in density)")]),
     Num("rho", "Material density", 0.284, "lb/in³", show=lambda v: v.mat == "other"),
     Choice("shape", "Shape", [(k, t) for k, (t, _) in F.items()]), Choice("units", "Dimensions in", [("in", "inches"), ("ft", "feet"), ("mm", "millimetres"), ("cm", "centimetres")])]
    + [Num(f, label(f), start(f), show=has(f)) if f != "n" else Int(f, label(f), start(f), show=has(f)) for f in ("n", "x", "y", "z", "d", "d2", "h", "s", "vol")]
    + [Num("count", "How many of these", 1.0), Num("prev", "Weight carried forward", 0.0, "lb"),
       Data("data", "Materials: name, lb/in³", "WEIGHT.DAT", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
