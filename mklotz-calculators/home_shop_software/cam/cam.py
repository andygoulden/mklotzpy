"""
Design a disc cam that lifts a follower smoothly through a chosen rise. The program gives the
co-ordinates of the cam profile and checks the pressure angle, the angle at which the cam pushes on
the follower. Keep it below about 35° to avoid jamming the follower sideways in its guide.

### Types of motion

| Motion | Character |
|---|---|
| Straight line | Constant velocity, with short parabolic ends to avoid infinite acceleration |
| Parabolic | Smallest peak acceleration, but it changes abruptly and causes shocks |
| Simple harmonic | Smooth, but acceleration still steps at the ends and can cause vibration |
| Cycloidal | **Recommended** - no shocks, low vibration and wear |

### How it works

For a follower displacement `d(θ)` with derivative `d'(θ)`, the cam surface is at radius
`sqrt((Rb + d + Rr)² + d'²) - Rr` and the pressure angle is `atan(d' / (Rb + d + Rr))`, where `Rb` is
the base circle radius and `Rr` the roller radius (zero for a flat follower). Angles in the table are
measured from the highest point of the cam. The falling side is a mirror image.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


NAMES = [("cyc", "Cycloidal (recommended)"), ("shm", "Simple harmonic"), ("par", "Parabolic"), ("lin", "Straight line")]
lin = lambda v: v.motion == "lin"
curve = lambda v: v.motion != "lin"


def motion(v):
    """Returns (rise, beta in degrees, f(theta_deg) -> displacement, velocity/rad, acceleration/rad²)."""
    if v.motion == "lin":
        need(v.risel > 0 and v.risea > 0 and v.rised > 0 and v.betal > 0, "All rises and angles must be greater than zero.")
        ba, bd = 2 * v.betal * v.risea / v.risel * RPD, 2 * v.betal * v.rised / v.risel * RPD
        bl = v.betal * RPD
        rise = v.risea + v.risel + v.rised
        def f(t):
            t *= RPD
            if t <= ba:
                return v.risea * (t / ba) ** 2, 2 * v.risea * t / ba ** 2, 2 * v.risea / ba ** 2
            if t >= ba + bl:
                t -= ba + bl
                return (rise - v.rised * ((bd - t) / bd) ** 2, v.risel / bl - 2 * v.rised * t / bd ** 2,
                        -2 * v.rised / bd ** 2)
            return v.risea + v.risel * (t - ba) / bl, v.risel / bl, 0.0
        return rise, (ba + bl + bd) * DPR, f
    need(v.rise > 0 and v.beta > 0, "The rise and rotation angle must be greater than zero.")
    rise, b = v.rise, v.beta * RPD
    def f(t):
        q = t * RPD / b
        if v.motion == "par":
            if q <= 0.5:
                return 2 * rise * q * q, 4 * rise / b * q, 4 * rise / b ** 2
            return rise * (1 - 2 * (1 - q) ** 2), 4 * rise / b * (1 - q), -4 * rise / b ** 2
        if v.motion == "shm":
            return (rise / 2 * (1 - math.cos(PI * q)), PIO2 * rise / b * math.sin(PI * q),
                    PIO2 * PI * rise / b ** 2 * math.cos(PI * q))
        return (rise * (q - math.sin(TWOPI * q) / TWOPI), rise / b * (1 - math.cos(TWOPI * q)),
                rise / b ** 2 * TWOPI * math.sin(TWOPI * q))
    return rise, v.beta, f


def compute(v, out):
    rr = v.rroll if v.follower == "roller" else 0.0
    need(v.rbase > 0 and rr >= 0, "The base circle radius must be greater than zero.")
    rise, beta, f = motion(v)
    need(beta <= 180, f"The rise takes {fx(beta, 1)} degrees, but it cannot take more than half a turn.")
    rows, hist, worst = [], [], (0.0, 0.0, 0.0)
    for t in frange(0, beta, v.astep):
        d, vel, acc = f(t)
        R = v.rbase + d + rr
        rc, pa = math.hypot(R, vel) - rr, math.atan2(vel, R)
        worst = max(worst, (pa, vel, d))
        a = (beta - t) * RPD - pa
        rows.append((beta - t, rc, rc * math.cos(a), rc * math.sin(a)))
        hist.append((t, d, vel, acc))
    pmax, vmax, dmax = worst
    out.value("Cam rise (stroke)", rise)
    out.value("Cam rotation during rise", beta, "deg")
    out.main("Maximum pressure angle", pmax * DPR, "deg")
    if pmax * DPR > 35:
        out.warn("The pressure angle should be less than 35 deg to limit side thrust on the follower. "
                 "Use a larger base circle (see the table below).")
    out.table(["Pressure angle (deg)", "Base radius"],
              [(15 + 2.5 * i, vmax / tand(15 + 2.5 * i) - dmax - rr) for i in range(13)], 4,
              "Base radius needed for other pressure angles")
    out.table(["Angle", "Radius", "X", "Y"], rows, 4, "Cam profile (angle from the highest point, origin at the cam centre)")
    out.rows, out.hist, out.beta, out.rise, out.rr = rows, hist, beta, rise, rr


def draw(v, out):
    g = Drawing("Cam profile")
    up = [(x, y) for _, _, x, y in out.rows]
    s = math.degrees(math.atan2(up[0][1], up[0][0]))
    back = [p for p in g.arc_pts(0, 0, v.rbase, s, 360 - s, 80)]
    g.poly(up[::-1] + back + [(x, -y) for x, y in up], PART)
    g.circle(0, 0, v.rbase, "", TOOLINK, 1, DASH)
    tip = v.rbase + out.rise
    if out.rr:
        g.circle(tip + out.rr, 0, out.rr, TOOL, TOOLINK)
    else:
        g.rect(tip, -0.4 * v.rbase, tip + 0.12 * v.rbase, 0.4 * v.rbase, TOOL, TOOLINK)
    g.cross(0, 0)
    g.dim(0, 0, v.rbase * cosd(200), v.rbase * sind(200), f"base R {fg(v.rbase)}")
    g.dim(v.rbase, 0, tip, 0, f"rise {fg(out.rise)}")
    t = [h[0] for h in out.hist]
    charts = []
    for i, (name, col) in enumerate((("Follower displacement", 0), ("Velocity (per radian)", 1), ("Acceleration (per radian²)", 2)), 1):
        c = Chart(name, "Cam rotation from start of rise (deg)" if i == 3 else "", "")
        c.line(t, [h[i] for h in out.hist], color=SERIES[col])
        charts.append(c)
    return [g] + charts


calc = Calculator(
    "Cam design",
    "Profile co-ordinates and pressure angle for a disc cam with four kinds of follower motion.",
    [Choice("motion", "Follower motion", NAMES),
     Choice("follower", "Type of cam follower", [("flat", "Flat-faced"), ("roller", "Roller")]),
     Num("rroll", "Radius of roller", 0.25, show=lambda v: v.follower == "roller"),
     Num("rbase", "Base circle radius", 1.625, help="The lowest part of the cam"),
     Num("risea", "Rise during acceleration", 0.1, show=lin), Num("risel", "Rise during linear motion", 1.0, show=lin),
     Num("rised", "Rise during deceleration", 0.15, show=lin),
     Num("betal", "Rotation during linear motion", lambda v: 120 / (1 + 2 * (v.risea + v.rised) / v.risel), "deg", show=lin, places=4),
     Num("rise", "Cam rise", 1.25, show=curve), Num("beta", "Cam rotation angle for the rise", 120.0, "deg", show=curve),
     Num("astep", "Angular step for the table", 1.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
