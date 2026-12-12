"""
Ten small calculators that come up all the time in the shop:

* **Ratio**: solve `a/b = c/d` for the one you don't know.
* **Parallel sum**: `1/Z = 1/x1 + 1/x2 + ...`, for resistors in parallel, springs in series or lenses.
* **RSS**: `sqrt(x1² + x2² + ...)`, for combining independent tolerances.
* **RMS**: `sqrt((x1² + x2² + ...) / n)`.
* **Statistics**: largest, smallest, median, mean and standard deviation.
* **Angles**: degrees, minutes and seconds to decimal degrees, and back.
* **Screw numbers**: the major diameter of a numbered American screw, `0.060 + 0.013 × number` inches.
* **Interpolation** between two known points.
* **Scaling** from a drawing to the real thing.

For the ones that take a list, type the numbers with spaces or commas between them. To take out a number you regret, just delete it; there is no need to enter it as a negative, as in the DOS version.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


OPS = [("ratio", "Ratio: a/b = c/d"), ("par", "Parallel sum: 1/Z = 1/x1 + 1/x2 + ..."), ("rss", "RSS: root of sum of squares"), ("rms", "RMS: root of mean square"),
       ("stat", "Statistics: mean, median, deviation"), ("dms", "Degrees, minutes, seconds to decimal"), ("deg", "Decimal degrees to deg, min, sec"),
       ("screw", "Screw number to major diameter"), ("interp", "Interpolation"), ("scale", "Scaling from a drawing")]


def numbers(s):
    try:
        x = [num(t) for t in s.replace(",", " ").replace(";", " ").split()]
    except ValueError as e:
        raise CalcError(str(e).replace("'", "“", 1).replace("'", "”", 1) + ".") from None
    need(x, "Type at least one number.")
    return x


def compute(v, out):
    o = v.op
    if o == "ratio":
        k = {n: v[n] for n in "abcd"}
        un = [n for n in "abcd" if k[n] is None]
        need(len(un) == 1, "Fill in three of a, b, c and d, and leave the one you want blank.")
        need(all(k[n] for n in "abcd" if n != un[0]), "None of the numbers can be zero.")
        a, b, c, d = (k[n] for n in "abcd")
        x = {"a": lambda: b * c / d, "b": lambda: a * d / c, "c": lambda: a * d / b, "d": lambda: b * c / a}[un[0]]()
        out.main(un[0], fg(x, 8))
    elif o in ("par", "rss", "rms", "stat"):
        x = numbers(v.list)
        n = len(x)
        if o == "par":
            need(all(x), "None of the numbers can be zero.")
            s = sum(1 / t for t in x)
            need(abs(s) > 1e-300, "These cancel out exactly, so Z is infinite.")
            out.main("Z", fg(1 / s, 8))
        elif o == "stat":
            m = sum(x) / n
            y = sorted(x)
            out.value("How many numbers", n)
            out.main("Mean", fg(m, 8))
            out.main("Median", fg((y[n // 2] + y[(n - 1) // 2]) / 2, 8))
            if n > 1:
                out.main("Standard deviation", fg(math.sqrt(sum((t - m) ** 2 for t in x) / (n - 1)), 8))
            out.value("Largest", fg(y[-1], 8))
            out.value("Smallest", fg(y[0], 8))
            out.value("Sum", fg(sum(x), 8))
            out.x, out.m = x, m
        else:
            s = sum(t * t for t in x)
            out.main(o.upper(), fg(math.sqrt(s if o == "rss" else s / n), 8))
    elif o == "dms":
        sg = -1 if v.dd < 0 else 1
        out.t = sg * (abs(v.dd) + v.mm / 60 + v.ss / 3600)
        out.main("Decimal degrees", out.t, "deg", 6)
        out.value("", out.t * RPD, "radians", 6)
    elif o == "deg":
        out.t = v.ang
        out.main("Angle", dms(v.ang))
        s = round(abs(v.ang) * 3600)
        out.value("Error from rounding to a second", abs(s / 3600 - abs(v.ang)), "deg", 6)
    elif o == "screw":
        need(v.sn >= 0, "The screw number cannot be negative. (Sizes 00 and 000 are 0.047 and 0.034 in.)")
        d = .06 + .013 * v.sn
        out.main("Major diameter", d, "in", 3)
        out.value("", d * MPI, "mm", 3)
    elif o == "interp":
        need(v.x1 != v.x2, "X1 and X2 must be different.")
        y = v.y1 + (v.y2 - v.y1) * (v.xi - v.x1) / (v.x2 - v.x1)
        out.main("Interpolated value of y", y, places=6)
        if not min(v.x1, v.x2) <= v.xi <= max(v.x1, v.x2):
            out.warn("x is outside the two known points, so this is an extrapolation.")
        out.y = y
    else:
        need(v.draw > 0 and v.real > 0, "The lengths must be greater than zero.")
        f = v.draw / v.real
        out.main("Real length of the other object", v.xd / f, "in")
        out.value("Scale", f"{fx(f)} in/in  =  {fx(f * 12)} in/ft")
        out.value("", f"1 : {fg(1 / f)}")


def draw(v, out):
    if v.op == "stat" and len(out.x) > 1:
        g = Chart("Your numbers", "Order entered", "Value")
        g.points(list(range(1, len(out.x) + 1)), out.x, "numbers")
        g.hline(out.m, "mean")
        return g
    if v.op == "interp":
        g = Chart("Interpolation", "x", "y")
        xs = sorted({v.x1, v.x2, v.xi})
        g.line(xs, [v.y1 + (v.y2 - v.y1) * (x - v.x1) / (v.x2 - v.x1) for x in xs], "straight line")
        g.points([v.xi], [out.y], "interpolated")
        return g
    if v.op in ("dms", "deg") and 0 < abs(out.t) < 360:
        g = Drawing("The angle")
        t = out.t
        g.sector(0, 0, .5, min(0, t), max(0, t), PART)
        g.line(0, 0, 1, 0, INK, 2)
        g.line(0, 0, cosd(t), sind(t), INK, 2)
        g.text(.62 * cosd(t / 2), .62 * sind(t / 2), dms(t), size=13)
        return g
    return None


on = lambda *k: lambda v: v.op in k
calc = Calculator(
    "Small shop calculators",
    "Ratios, parallel sums, RSS, statistics, angles, screw sizes, scaling.",
    [Choice("op", "Calculation", OPS),
     Num("a", "a", 3.0, show=on("ratio"), optional=True), Num("b", "b", 4.0, show=on("ratio"), optional=True),
     Num("c", "c", 6.0, show=on("ratio"), optional=True), Num("d", "d", None, show=on("ratio"), optional=True),
     Text("list", "Numbers", "10, 20, 30", show=on("par", "rss", "rms", "stat")),
     Num("dd", "Degrees", 30.0, "deg", show=on("dms")), Num("mm", "Minutes", 15.0, "min", show=on("dms")), Num("ss", "Seconds", 45.0, "sec", show=on("dms")),
     Num("ang", "Angle", 30.2625, "deg", show=on("deg")), Num("sn", "Screw number", 10.0, show=on("screw")),
     Num("x1", "X1", 2.3, show=on("interp")), Num("y1", "Y1", 0.832909, show=on("interp")), Num("x2", "X2", 2.5, show=on("interp")),
     Num("y2", "Y2", 0.916291, show=on("interp")), Num("xi", "x to find y for", 2.4, show=on("interp")),
     Num("draw", "Length of a known object on the drawing", 0.25, "in", show=on("scale")), Num("real", "Real length of that object", 12.0, "in", show=on("scale")),
     Num("xd", "Length of another object on the drawing", 0.1, "in", show=on("scale"))],
    compute, draw)


if __name__ == "__main__":
    calc.main()
