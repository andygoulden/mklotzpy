"""
The perimeter of an ellipse has no simple formula. This gives an exact figure and shows how close some well-known approximations come, along with the area, eccentricity and
foci.

### How it works

The exact perimeter is `4 a E(e)`, where `E` is the complete elliptic integral of the second kind, worked out here by the arithmetic-geometric mean. The approximations are:

* root mean square: `2 PI sqrt((a² + b²) / 2)`, which can be several percent out
* Ramanujan's first: `PI (3(a + b) - sqrt((3a + b)(a + 3b)))`
* Ramanujan's second: `PI (a + b) (1 + 3x² / (10 + sqrt(4 - 3x²)))`, where `x = (a - b) / (a + b)`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def perimeter(a, b):
    x, y, s, k = a, b, 0.0, .5
    s = k * (a * a - b * b)
    for _ in range(60):
        x, y, c = (x + y) / 2, math.sqrt(x * y), (x - y) / 2
        k *= 2
        s += k * c * c
        if c < 1e-17 * a:
            break
    return 2 * PI * (a * a - s) / x


def compute(v, out):
    need(v.a > 0 and v.b > 0, "Both semi-axes must be greater than zero.")
    a, b = max(v.a, v.b), min(v.a, v.b)
    x = (a - b) / (a + b)
    e = perimeter(a, b)
    out.main("Perimeter", e)
    out.main("Area", PI * a * b)
    out.value("Eccentricity", math.sqrt(a * a - b * b) / a)
    out.value("Flattening", (a - b) / a)
    out.value("Centre to each focus", math.sqrt(a * a - b * b))
    app = [("Root mean square", TWOPI * math.sqrt((a * a + b * b) / 2)), ("Ramanujan 1", PI * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))),
           ("Ramanujan 2", PI * (a + b) * (1 + 3 * x * x / (10 + math.sqrt(4 - 3 * x * x))))]
    out.table(["Approximation", "Perimeter", "Error %"], [(n, p, 100 * (e - p) / e) for n, p in app], [0, 4, 6], "Approximations to the perimeter")


def draw(v, out):
    a, b = max(v.a, v.b), min(v.a, v.b)
    f = math.sqrt(a * a - b * b)
    g = Drawing("Ellipse")
    g.poly([(a * math.cos(TWOPI * i / 120), b * math.sin(TWOPI * i / 120)) for i in range(120)])
    g.axis(-1.1 * a, 0, 1.1 * a, 0)
    g.axis(0, -1.15 * b, 0, 1.15 * b)
    for s in (1, -1):
        g.dot(s * f, 0, 4, TOOLINK)
    g.text(f, 0, "focus", dy=16, size=11, color=TOOLINK)
    g.dim(0, 0, a, 0, f"a {fg(a)}", 0)
    g.dim(0, 0, 0, b, f"b {fg(b)}", 0)
    return g


calc = Calculator(
    "Ellipse",
    "Perimeter, area and foci of an ellipse.",
    [Num("a", "Semi-major axis", 10.0), Num("b", "Semi-minor axis", 3.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
