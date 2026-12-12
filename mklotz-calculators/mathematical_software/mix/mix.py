"""
A calculator for lengths in mixed units. Add 3.2 inches to 1.5 cm, multiply by another length to get an area, and see the answer in metres, centimetres, millimetres, yards, feet and inches at once,
as well as in feet and fractional inches.

Type one entry to a line: an operator (`+ - * /`), a number and a unit. The running total is shown after each. If you leave out the operator, the number is added. If you leave out the unit, the default unit is used.

* Numbers can be `7`, `.2`, `1.23`, `3/4` or `4&3/8` (or `4 3/8`).
* Units are `m`, `cm`, `mm`, `yd`, `ft` and `in`, plus `nd` for a plain number with no dimension.
* A line saying `clear` starts again, and anything after a semicolon is a comment.
* `unit=mm` and `scale=12` on a line of their own change those settings from there on.

Multiplying or dividing by a length changes the dimension: length × length is an area. The scale factor multiplies every length, for taking dimensions from a scale drawing.

### Example

The area of a circle of 5.25 in radius:

```
5.25 in
* 5&1/4 in
* 3.14159 nd
```
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import re
from fractions import Fraction

UNITS = {"m": .0254, "cm": 2.54, "mm": 25.4, "yd": 1 / 36, "ft": 1 / 12, "in": 1.0}


def number(s):
    s = s.replace("&", " ").strip()
    try:
        return num(s)
    except ValueError:
        raise CalcError(f"“{s}” is not a number.") from None


def feet(x, den):
    """x inches as feet and fractional inches."""
    n = round(abs(x) * den)
    f, n = divmod(n, 12 * den)
    w, n = divmod(n, den)
    r = Fraction(n, den)
    s = f"{w}" + (f" {r.numerator}/{r.denominator}" if r else "") if w or not r else f"{r.numerator}/{r.denominator}"
    return ("-" if x < 0 else "") + (f"{f} ft  " if f else "") + s + " in", (f * 12 + w + float(r)) - abs(x)


def compute(v, out):
    val, dim, unit, scale = 0.0, 0, v.unit, v.scale                  # val is in inches to the power dim
    need(v.den >= 1, "The fraction accuracy must be 1 or more.")
    places = max(0, min(15, v.places))
    rows = []
    def show(u):
        if dim == 0:
            return fx(val, places)
        u = u if u in UNITS else "in"
        return f"{fx(val * UNITS[u] ** dim, places)} {u}" + (f"^{dim}" if dim != 1 else "")
    for n, line in enumerate(data_lines(v.data), 1):
        t = line.lower().strip()
        where = f"Line {n} ({line}): "
        if t == "clear":
            val, dim = 0.0, 0
            rows.append((line, "0"))
            continue
        m = re.fullmatch(r"(unit|scale)\s*=\s*(.+)", t)
        if m:
            if m[1] == "unit":
                need(m[2] in UNITS or m[2] == "nd", where + "unknown unit.")
                unit = m[2]
            else:
                scale = number(m[2])
            rows.append((line, ""))
            continue
        m = re.fullmatch(r"([-+*/]?)\s*([\d.][\d.&/\s]*(?:e[-+]?\d+)?)\s*([a-z]*)", t)
        need(m, where + "this should be an operator, a number and a unit, such as + 1.5 cm.")
        op, x, u = m[1] or "+", number(m[2]), m[3] or unit
        need(u in UNITS or u == "nd", where + f"unknown unit “{u}”.")
        d = 0 if u == "nd" else 1
        if d:
            x = x / UNITS[u] * scale
        if op in "+-":
            if val == 0 and dim == 0:
                dim = d
            need(dim == d, where + ("you cannot add a plain number to a dimension." if dim and not d else "that does not have the same dimension as the running total."))
            val += x if op == "+" else -x
        elif op == "*":
            val, dim = val * x, dim + d
        else:
            need(x, where + "you cannot divide by zero.")
            val, dim = val / x, dim - d
        rows.append((line, show(u if u != "nd" else unit)))
    need(rows, "Type one entry to a line, such as + 3.2 in.")
    out.x, out.dim = val, dim
    if dim == 0:
        out.main("Answer", fx(val, places))
    else:
        e = f"^{dim}" if dim != 1 else ""
        for u, f in UNITS.items():
            out.value("Answer" if u == "m" else "", f"{val * f ** dim:,.{places}f} {u}{e}", main=True)
        if dim == 1:
            s, err = feet(val, v.den)
            out.main("", s)
            if abs(err) > 1e-9:
                out.value("Rounding of that fraction", f"{err:+.5f} in")
    out.table(["Entry", "Running total"], rows, 0, "Working")


def draw(v, out):
    L = abs(out.x)
    if out.dim != 1 or not 0.05 <= L <= 24:
        return None
    n = max(1, math.ceil(L + .15))
    g = Drawing("The length on a rule")
    h = max(.5, n * .16)
    g.rect(0, 0, n, h, "#fdf6df")
    div = 16 if n <= 4 else 8 if n <= 10 else 2
    for i in range(n * div + 1):
        x = i / div
        k = h * (.34 if i % div == 0 else .24 if i * 2 % div == 0 else .17 if i * 4 % div == 0 else .11)
        g.line(x, h, x, h - k, INK, 1)
        if i % div == 0 and 0 < i < n * div:
            g.text(x, h - k, str(i // div), dy=10, size=11)
    step = 1 if n <= 5 else 5 if n <= 14 else 10
    for i in range(0, int(n * 25.4 / step) + 1):
        mm = i * step
        k = h * (.3 if mm % 10 == 0 else .2 if mm % 5 == 0 else .12)
        g.line(mm / 25.4, 0, mm / 25.4, k, INK, 1)
        if mm % (10 if n <= 8 else 50) == 0 and mm:
            g.text(mm / 25.4, k, str(mm), dy=-8, size=10)
    g.rect(0, h, L, h * 1.18, TOOL, TOOLINK)
    g.line(L, -.06 * h, L, h * 1.3, TOOLINK, 1.6)
    g.text(L, h * 1.3, f"{fx(L)} in  =  {fx(L * 25.4, 2)} mm", dy=-10, anchor="e" if L > n / 2 else "w", bold=True, color=TOOLINK)
    return g


calc = Calculator(
    "Mixed-unit length calculator",
    "Add, subtract, multiply and divide lengths in different units.",
    [Choice("unit", "Default unit", [("in", "inches"), ("ft", "feet"), ("yd", "yards"), ("mm", "millimetres"), ("cm", "centimetres"), ("m", "metres"), ("nd", "none (plain numbers)")]),
     Num("scale", "Scale factor for lengths", 1.0), Int("den", "Show inches to the nearest 1/", 64), Int("places", "Decimal places", 4),
     Data("data", "Entries, one per line", text="+ 3.2 in\n+ 1.5 cm", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
