"""Maths, parsing and formatting helpers shared by every calculator."""
import math

PI = math.pi
TWOPI = 2 * math.pi
PIO2 = math.pi / 2
RPD = math.pi / 180          # radians per degree
DPR = 180 / math.pi          # degrees per radian
MPI = 25.4                   # millimetres per inch


def sind(a): return math.sin(a * RPD)
def cosd(a): return math.cos(a * RPD)
def tand(a): return math.tan(a * RPD)


def asn(a):
    """asin() that clamps slightly out-of-range arguments, like the original ASN macro."""
    return math.asin(max(-1.0, min(1.0, a)))


def acs(a): return math.acos(max(-1.0, min(1.0, a)))
def asnd(a): return DPR * asn(a)
def acsd(a): return DPR * acs(a)
def atand(a): return DPR * math.atan(a)
def atan2d(s, c): return DPR * math.atan2(s, c) if (s or c) else 0.0
def sgn(a): return (a > 0) - (a < 0)
def frac(a): return a - math.floor(a)
def sqr(a): return a * a
def hypot(*a): return math.sqrt(sum(x * x for x in a))


def frange(a, b, step):
    """a, a+step, ... up to and including b (tolerant of rounding)."""
    if step <= 0:
        raise CalcError("The step size must be greater than zero.")
    n = int(math.floor((b - a) / step + 1e-9))
    if n > 100000:
        raise CalcError("That step size would produce too many rows - use a larger one.")
    return [a + i * step for i in range(n + 1)]


class CalcError(Exception):
    """Raised by a calculator when the inputs do not describe a solvable problem."""


class Cancelled(Exception):
    """Raised inside a long search when the user presses Stop."""


def need(cond, message):
    if not cond:
        raise CalcError(message)


def dms_parts(a):
    s = int(round(abs(a) * 3600))
    return (-1 if a < 0 else 1), s // 3600, s // 60 % 60, s % 60


def dms(a):
    """Angle in degrees -> '12° 34' 56"'."""
    sg, d, m, s = dms_parts(a)
    return f"{'-' if sg < 0 else ''}{d}° {m:02d}' {s:02d}\""


def num(s):
    """Parse a number the way a machinist writes it: 1.5, 3/16, 1 1/2, 1-1/2, -2e3."""
    t = str(s).strip().replace("−", "-").replace('"', "")
    if not t:
        raise ValueError("a number is needed")
    try:
        x = float(t)
    except ValueError:
        neg = t.startswith("-")
        body = t.lstrip("+-").replace("-", " ").split()
        if not 1 <= len(body) <= 2:
            raise ValueError(f"'{s}' is not a number") from None
        x = 0.0
        for i, part in enumerate(body):
            try:
                if "/" in part:
                    a, b = part.split("/")
                    x += float(a) / float(b)
                elif i == 0:
                    x += float(part)
                else:
                    raise ValueError
            except (ValueError, ZeroDivisionError):
                raise ValueError(f"'{s}' is not a number") from None
        if neg:
            x = -x
    if not math.isfinite(x):
        raise ValueError(f"'{s}' is not a usable number")
    return x


def atof(s):
    """C atof(): leading number, or 0."""
    import re
    m = re.match(r"\s*[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?", s or "")
    return float(m.group(0)) if m else 0.0


def fx(x, places=4):
    """Fixed-point text without a negative zero."""
    if x is None:
        return "-"
    if isinstance(x, str):
        return x
    if isinstance(x, int):
        return str(x)
    s = f"{x:.{places}f}"
    return s[1:] if s.startswith("-") and not s.strip("-0.") else s


def fg(x, sig=6):
    """Compact general number for labels and defaults."""
    if isinstance(x, str):
        return x
    s = f"{x:.{sig}g}"
    return "0" if s == "-0" else s


def data_section(text):
    """The part of a .DAT file between STARTOFDATA and ENDOFDATA (or all of it)."""
    lines = text.replace("\r", "").replace("\x1a", "").split("\n")
    a = next((i for i, l in enumerate(lines) if "STARTOFDATA" in l), None)
    if a is not None:
        lines = lines[a + 1:]
    b = next((i for i, l in enumerate(lines) if "ENDOFDATA" in l), None)
    if b is not None:
        lines = lines[:b]
    return "\n".join(lines).strip("\n")


def data_lines(text):
    """Data lines with blank lines and ';' comments removed."""
    out = []
    for l in data_section(text).split("\n"):
        l = l.split(";")[0].strip()
        if l:
            out.append(l)
    return out


def data_rows(text):
    """Data lines split into fields on commas/tabs."""
    return [[f.strip() for f in l.replace("\t", ",").split(",") if f.strip()] for l in data_lines(text)]


def gcd(a, b):
    return math.gcd(int(a), int(b))
