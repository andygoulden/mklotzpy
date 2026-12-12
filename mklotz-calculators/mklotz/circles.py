"""Tangent circles and circles through points."""
import cmath
import math

from .util import need


def soddy(d1, d2, d3, outer=True):
    """Diameter of the circle touching three mutually tangent circles."""
    need(min(d1, d2, d3) > 0, "All diameters must be greater than zero.")
    s = 2 * math.sqrt(d1 * d2 * d3 * (d1 + d2 + d3))
    den = d2 * d3 + d1 * (d2 + d3) + (-s if outer else s)
    need(abs(den) > 1e-12 * s, "These three circles lie along a straight line, so the surrounding circle is infinite.")
    return abs(d1 * d2 * d3 / den)


def three(d1, d2, d3):
    """Centres of three mutually tangent circles, the first at the origin."""
    a, b, c = (d1 + d2) / 2, (d1 + d3) / 2, (d2 + d3) / 2
    x = (a * a + b * b - c * c) / (2 * a)
    return [(0.0, 0.0), (a, 0.0), (x, math.sqrt(max(0.0, b * b - x * x)))]


def soddy_centre(ds, d, outer=True):
    """Centre of the Soddy circle of diameter d for circles ds placed by three()."""
    z = [complex(*p) for p in three(*ds)]
    k = [2 / x for x in ds]
    k4 = (-2 if outer else 2) / d
    zk = [a * b for a, b in zip(z, k)]
    s = zk[0] * zk[1] + zk[1] * zk[2] + zk[2] * zk[0]
    best = min(((sum(zk) + sgn * 2 * cmath.sqrt(s)) / k4 for sgn in (1, -1)),
               key=lambda q: sum(abs(abs(q - a) - abs(d / 2 + (-1 if outer else 1) * x / 2)) for a, x in zip(z, ds)))
    return best.real, best.imag


def through(p1, p2, p3):
    """(xc, yc, r) of the circle through three points."""
    (ax, ay), (bx, by), (cx, cy) = p1, p2, p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    need(abs(d) > 1e-12 * max(1e-30, (bx - ax) ** 2 + (by - ay) ** 2 + (cx - ax) ** 2 + (cy - ay) ** 2),
         "The three points lie on a straight line.")
    a, b, c = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
    x = (a * (by - cy) + b * (cy - ay) + c * (ay - by)) / d
    y = (a * (cx - bx) + b * (ax - cx) + c * (bx - ax)) / d
    return x, y, math.hypot(ax - x, ay - y)
