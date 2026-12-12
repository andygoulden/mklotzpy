"""Curves and solids used by more than one calculator."""
import math

from .util import need


def spline(p):
    """Natural cubic spline through points p (sorted by x), returned as a function."""
    n = len(p)
    x, y = [a for a, _ in p], [b for _, b in p]
    u = [x[i + 1] - x[i] for i in range(n - 1)]
    need(min(u) > 0, "Two points on a smooth curve have the same x.")
    d = [0.0] + [2 * (x[i + 1] - x[i - 1]) for i in range(1, n - 1)] + [0.0]
    w = [0.0] + [6 * ((y[i + 1] - y[i]) / u[i] - (y[i] - y[i - 1]) / u[i - 1]) for i in range(1, n - 1)] + [0.0]
    for i in range(1, n - 2):
        w[i + 1] -= w[i] * u[i] / d[i]
        d[i + 1] -= u[i] * u[i] / d[i]
    q = [0.0] * n
    for i in range(n - 2, 0, -1):
        q[i] = (w[i] - u[i] * q[i + 1]) / d[i]

    def c(t):
        return t * t * t - t

    def f(z):
        i = next((i for i in range(n - 1) if z <= x[i + 1]), n - 2)
        t = (z - x[i]) / u[i]
        return t * y[i + 1] + (1 - t) * y[i] + u[i] ** 2 * (c(t) * q[i + 1] + c(1 - t) * q[i]) / 6
    return f


def wedge(h, s, r):
    """Volume cut from a cone (height h, base radius r) by a plane parallel to its axis;
    s is the width of the piece at the base."""
    cone = math.pi * r * r * h / 3
    c = abs(r - s) / r
    if c < 1e-12:
        return cone / 2
    if c >= 1:
        return 0.0 if s < r else cone
    t = math.acos(c)
    v = h * r * r * (t - 2 * math.sin(t) * c + c ** 3 * math.log(math.tan(t) + 1 / c)) / 3
    return v if s < r else cone - v
