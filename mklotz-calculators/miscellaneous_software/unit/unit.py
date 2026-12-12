"""
Convert almost any unit into any other compatible one, including combinations: `60 mph` to `ft/sec`, `35 psi` to `newton/cm^2`, `1 acre` to `yards^2`.

### Writing units

* Upper or lower case, singular or plural, makes no difference.
* Put a prefix such as `kilo`, `milli` or `micro` directly in front: `kilometer`, `microsecond`.
* Use `^` for powers, and `*` and `/` to combine: `lb/in^3`, `kg*m/sec^2`. Every unit after a `/` is divided.

The answer is also given in every other unit of the same kind. Choose *List units* to see which units there are, by type or by part of their name.

Temperatures are not included, because their scales do not all start from the same zero. Use TEMP for those.

### Adding your own

The data block holds all the units. Each line gives a name, how many of them make one basic metric unit (`1/` is allowed) and the powers of length, mass, time, angle, solid angle, charge and amount. Add your own line under `BEGINMIXED`, then press *Save as*. `FIRKIN`, `FORTNIGHT` and `FURLONG` are already there.

### How it works

Each unit is reduced to metres, kilograms, seconds, radians, steradians, coulombs and plain numbers. If both sides come to the same powers of these, the conversion is their ratio.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import re

DIM_NAMES = ["length", "mass", "time", "angle", "solid angle", "charge", "amount"]
BASE = ["m", "kg", "sec", "rad", "sr", "C", "nd"]
TYPES = [("amount", (0, 0, 0, 0, 0, 0, 1)), ("length", (1, 0, 0, 0, 0, 0, 0)), ("area", (2, 0, 0, 0, 0, 0, 0)), ("volume", (3, 0, 0, 0, 0, 0, 0)), ("mass", (0, 1, 0, 0, 0, 0, 0)),
         ("time", (0, 0, 1, 0, 0, 0, 0)), ("speed", (1, 0, -1, 0, 0, 0, 0)), ("acceleration", (1, 0, -2, 0, 0, 0, 0)), ("force", (1, 1, -2, 0, 0, 0, 0)), ("torque or energy", (2, 1, -2, 0, 0, 0, 0)),
         ("power", (2, 1, -3, 0, 0, 0, 0)), ("pressure", (-1, 1, -2, 0, 0, 0, 0)), ("angle", (0, 0, 0, 1, 0, 0, 0)), ("angular speed or frequency", (0, 0, -1, 1, 0, 0, 0)), ("solid angle", (0, 0, 0, 0, 1, 0, 0)),
         ("electric current", (0, 0, -1, 0, 0, 1, 0)), ("electric charge", (0, 0, 0, 0, 0, 1, 0))]


def load(text):
    """Prefixes {name: factor} and units {name: (number per basic unit, powers)} from the data."""
    pre, units, kind, pw = {}, {}, None, None
    val = lambda s: 1 / atof(s.split("/")[1]) if "/" in s else atof(s)
    for l in text.replace("\r", "").split("\n"):
        l = l.split(";")[0].strip().upper()
        if l.startswith("ENDOFDATA"):
            break
        if l.startswith("BEGIN"):
            kind = l
        elif "=" in l:
            n, r = (x.strip() for x in l.split("=", 1))
            r = [x.strip() for x in r.split(",")]
            try:
                if kind == "BEGINPREFIX":
                    pre[n] = val(r[0])
                elif n == "NEWUNIT":
                    pw = tuple(int(x) for x in (r + ["0"] * 7)[:7])
                elif kind == "BEGINPRIMARY":
                    units[n] = (val(r[0]), pw)
                else:
                    units[n] = (val(r[0]), tuple(int(x) for x in (r[1:] + ["0"] * 7)[:7]))
            except (ValueError, ZeroDivisionError):
                raise CalcError(f"The data line for {n} cannot be read.") from None
    need(units, "No units were found in the data.")
    return pre, units


def find(name, pre, units):
    """(basic units in one of these, powers) for a possibly prefixed or plural name."""
    n = name.upper()
    forms = [n] + [n[:-k] for k, e in ((1, "S"), (2, "ES"), (3, "IES")) if n.endswith(e) and len(n) > k]
    for f in forms:
        if f in units and units[f][0]:
            return 1 / units[f][0], units[f][1]
    for p, x in sorted(pre.items(), key=lambda i: -len(i[0])):
        for f in forms:
            if f.startswith(p) and units.get(f[len(p):], (0,))[0]:
                return x / units[f[len(p):]][0], units[f[len(p):]][1]
    near = [u for u in units if u.startswith(n[:3])][:6]
    raise CalcError(f"I don't know the unit “{name}”." + (f" Did you mean {', '.join(x.lower() for x in near)}?" if near else ""))


def analyse(text, pre, units):
    t = text.strip()
    need(t, "Enter a unit.")
    f, pw = 1.0, [0] * 7
    parts = re.split(r"\s*([*/])\s*", re.sub(r"\bper\b", "/", t, flags=re.I))
    sign = 1
    for i, p in enumerate(parts):
        if i % 2:
            sign = -1 if p == "/" else 1
            continue
        if p == "1":
            continue
        m = re.fullmatch(r"([A-Za-z][A-Za-z0-9]*?)(?:\s*\^\s*(-?\d))?", p.strip())
        need(m, f"I can't read “{p or t}”. Try something like lb/in^3.")
        x, d = find(m[1], pre, units)
        k = sign * int(m[2] or 1)
        f *= x ** k
        pw = [a + b * k for a, b in zip(pw, d)]
    return f, tuple(pw)


def powers(pw, names):
    s = lambda sg: " ".join(n + (f"^{abs(p)}" if abs(p) != 1 else "") for n, p in zip(names, pw) if p * sg > 0)
    a, b = s(1), s(-1)
    return (a or "1") + (f" / {b}" if b else "")


def compute(v, out):
    pre, units = load(v.data)
    out.bars = None
    if v.mode == "list":
        want = dict(TYPES).get(v.type)
        names = sorted(n for n, (_, p) in units.items() if (v.type == "all" or p == want) and v.find.strip().upper() in n)
        out.value("Units found", len(names))
        rows = [(n.lower(), fg(1 / units[n][0], 8) if units[n][0] else "-", powers(units[n][1], BASE)) for n in names]
        out.table(["Unit", "One is", "Basic units"], rows, 0, "Units")
        out.table(["Prefix", "Value"], [(n.lower(), fg(x)) for n, x in pre.items()], 0, "Prefixes")
        return
    f, p = analyse(v.frm, pre, units)
    g, q = analyse(v.to, pre, units)
    need(p == q, f"Those are not the same kind of thing: {v.frm} is {powers(p, DIM_NAMES)}, but {v.to} is {powers(q, DIM_NAMES)}.")
    y = v.x * f / g
    out.main(f"{fg(v.x, 10)} {v.frm}", f"{fg(y, 8)} {v.to}")
    out.value("In basic units", f"{fg(v.x * f, 8)} {powers(p, BASE)}")
    name = next((n for n, d in TYPES if d == p), None)
    out.value("Type of quantity", name or powers(p, DIM_NAMES))
    same = sorted((n, v.x * f * k) for n, (k, d) in units.items() if d == p and k)
    if same:
        out.table(["Unit", "Value"], [(n.lower(), fg(x, 8)) for n, x in same], 0, f"{fg(v.x)} {v.frm} in every unit of this kind")


conv, lst = (lambda v: v.mode == "conv"), (lambda v: v.mode == "list")
calc = Calculator(
    "Unit conversion",
    "Convert between 240 units of length, force, pressure, energy and more.",
    [Choice("mode", "What to do", [("conv", "Convert"), ("list", "List units")]), Num("x", "Amount", 60.0, show=conv), Text("frm", "From", "mph", show=conv), Text("to", "To", "ft/sec", show=conv),
     Choice("type", "Type of unit", [("all", "all types")] + [n for n, _ in TYPES], show=lst), Text("find", "Containing the letters", "", show=lst),
     Data("data", "Units and prefixes", "UNIT.DAT", height=8)],
    compute)


if __name__ == "__main__":
    calc.main()
