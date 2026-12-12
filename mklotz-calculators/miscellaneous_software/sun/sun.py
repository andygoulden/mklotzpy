"""
Where the sun is, when it rises and sets, and how far a sundial will be out, for any place and time from 1800 to 2100. It also finds the equinoxes, the solstices, local solar noon and the day in a month when a sundial is most nearly right.

Put your own position in the data block: latitude (north positive), longitude (*west* positive, which is the opposite of most maps today), then your standard and daylight-saving offsets from Universal Time in hours. Use *Save as* to keep them, and *Open* to load them next time. London is `51.5`, `0.1`, `0`, `1`.

### What the results mean

* **Altitude** is the sun's height above the horizon, and **azimuth** its compass direction (N = 0, E = 90, S = 180, W = 270).
* **Declination** is the sun's latitude on the sky, and **right ascension** its longitude.
* **Equation of time** is how far a sundial is ahead of (+) or behind (-) the clock: `dial time = clock time + equation of time`, for a dial on your time zone's central meridian.
* **Hour angle** is how far the sun has moved past due south.
* For sundials, *gamma* is the angle between the shadow and a line square to the dial, *alpha* the angle from north × that line (east on a flat dial) and *beta* the angle from that line × east (north on a flat dial).

### How it works

The trigonometric series from the US Naval Observatory's *Almanac for Computers, 1978*. The sun's position is good to about one minute of arc. Sunrise and sunset are when the sun's upper edge touches a level horizon, and are good to a minute or two except near the poles.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import datetime


def place(v):
    d = [atof(r[0]) for r in data_rows(v.data)]
    need(len(d) >= 4, "The data needs four numbers: latitude, longitude, standard time offset and daylight-saving offset.")
    need(abs(d[0]) <= 90 and abs(d[1]) <= 180, "Latitude must be within \u00b190 and longitude within \u00b1180 degrees.")
    return d[:4]


def azimuth(lat1, lon1, lat2, lon2):
    x = sind(lon1 - lon2) * cosd(lat2)
    y = cosd(lat1) * sind(lat2) - sind(lat1) * cosd(lat2) * cosd(lon1 - lon2)
    return atan2d(x, y) % 360


def sun(t, lat, lon):
    """Everything about the sun at datetime t (UT); lon is positive west."""
    S, C = math.sin, math.cos
    ut = t.hour + t.minute / 60 + (t.second + t.microsecond / 1e6) / 3600
    day0 = t.date().toordinal() + 1721424.5                              # Julian date at 0h
    jd = day0 + ut / 24
    t1 = (jd + 49.3 / 86400 - 2415020) / 36525
    t2 = t1 * t1
    gmst = (6.67170278 + .0657098232 * (day0 - 2433282.5) + 1.0027379093 * ut) % 24
    gast = (gmst - .00029 * sind(372.1133 - .0529539 * (jd - 2433282.5))) % 24
    x = (279.697 + .98564734 * (jd - 2415020)) % 360 * RPD
    eqt = -97.8 * S(x) - 431.3 * C(x) + 596.6 * S(2 * x) - 1.9 * C(2 * x) + 4 * S(3 * x) + 19.3 * C(3 * x) - 12.7 * S(4 * x)
    G = RPD * ((358.475833 + 35999.04975 * t1 - .00015 * t2) % 360)
    L = RPD * ((279.696678 + 36000.76892 * t1 + .000303 * t2) % 360)
    Mo = RPD * ((270.434164 + 480960 * t1 + 307.883142 * t1 - .001133 * t2) % 360)
    N = RPD * ((259.183275 - 1800 * t1 - 134.142008 * t1 + .002078 * t2) % 360)
    V = RPD * ((212.603219 + 58320 * t1 + 197.803875 * t1 + .001286 * t2) % 360)
    M = RPD * ((319.529425 + 19080 * t1 + 59.8585 * t1 + .000181 * t2) % 360)
    J = RPD * ((225.444651 + 2880 * t1 + 154.906654 * t1) % 360)
    ts = (.39793 * S(L) + 9.998999e-3 * S(G - L) + .003334 * S(G + L) - .000208 * t1 * S(L) + .000042 * S(2 * G + L) - .00004 * C(L) - .000039 * S(N - L)
          - .00003 * t1 * S(G - L) - .000014 * S(2 * G - L) - .00001 * C(G - L - J) - .00001 * t1 * S(G + L))
    rs = (1.000421 - .033503 * C(G) - .00014 * C(2 * G) + .000084 * t1 * C(G) - .000033 * S(G - J) + .000027 * S(2 * (G - V)))
    ps = (-.041295 * S(2 * L) + .032116 * S(G) - .001038 * S(G - 2 * L) - .000346 * S(G + 2 * L) - .000095 - .00008 * t1 * S(G) - .000079 * S(N) + .000068 * S(2 * G)
          + .000046 * t1 * S(2 * L) + .00003 * S(Mo - L) - .000025 * C(G - J) + .000024 * S(4 * G - 8 * M + 3 * J) - .000019 * S(G - V) - .000017 * C(2 * (G - V)))
    ra = ((L * DPR + asnd(ps / math.sqrt(rs - ts * ts))) / 15) % 24
    dec = asnd(ts / math.sqrt(rs))
    gha = (15 * gast - 15 * ra) % 360
    lha = (gha - lon) % 360
    alt = asnd(sind(lat) * sind(dec) + cosd(lat) * cosd(dec) * cosd(lha))
    return dict(ra=ra, dec=dec, dist=math.sqrt(rs), gmst=gmst, gast=gast, ghaa=15 * gast, gha=gha, lha=lha, alt=alt, az=azimuth(lat, lon, dec, gha), eqt=eqt, sd=959.63 / 3600 / math.sqrt(rs))


def riseset(day, lat, lon):
    """Sunrise and sunset in hours UT from 0h on the given date (None if the sun does not rise or set)."""
    nn, out = day.timetuple().tm_yday, []
    for i in (0, 1):
        ts = nn + (6 + 12 * i + lon / 15) / 24
        m = .9856 * ts - 3.251
        l = (m + 1.916 * sind(m) + .02 * sind(2 * m) + 282.565) % 360
        a = atand(.91746 * tand(l))
        while abs(a - l) >= 10:
            a += 180
        sd = .39782 * sind(l)
        c = (cosd(90 + 5 / 6) - sd * sind(lat)) / max(1e-12, math.sqrt(1 - sd * sd) * cosd(lat))
        if abs(c) > 1:
            return None, None
        h = acsd(c) if i else 360 - acsd(c)
        out.append(((h + a) / 15 - .06571 * ts - 6.62) % 24 + lon / 15)
    return out


def shadow(alt, az, pphi, pth, gphi, gth):
    """Shadow of a unit gnomon on a plane; directions as azimuth, elevation."""
    u = lambda th, ph: (cosd(th) * sind(ph), cosd(th) * cosd(ph), sind(th))
    (a, b, c), (p, q, r), (d, e, f) = u(alt, az), u(pth, pphi), u(gth, gphi)
    k = a * p + b * q + c * r
    if k <= 1e-9:
        return None
    k = 1 / k
    ab, ac, bc = d * b - a * e, d * c - a * f, e * c - b * f
    x, y, z = k * (q * ab + r * ac), k * (r * bc - p * ab), -k * (p * ac + q * bc)
    ls = hypot(x, y, z)
    if ls < 1e-9:
        return None
    return acsd((x * r - z * p) / (ls * hypot(p, r))) if hypot(p, r) > 1e-9 else None, acsd((y * r - z * q) / (ls * hypot(q, r))) if hypot(q, r) > 1e-9 else None, acsd((x * p + y * q + z * r) / ls), ls


UTC = datetime.timezone.utc
now = lambda: datetime.datetime.now(UTC).replace(tzinfo=None, microsecond=0)
hour = datetime.timedelta(hours=1)


def seek(f, a, b):
    """Time of the lowest f between a and b (f has one dip)."""
    g = .6180339887
    for _ in range(60):
        c, d = b - (b - a) * g, a + (b - a) * g
        a, b = (a, d) if f(c) < f(d) else (c, b)
    return a + (b - a) / 2


def moment(v, lat, lon):
    m, D = v.mode, datetime.datetime
    dec = lambda t: sun(t, lat, lon)["dec"]
    if m == "now":
        return now()
    need(1800 <= v.y <= 2100, "The year must be between 1800 and 2100.")
    if m in ("spring", "autumn"):
        return seek(lambda t: abs(dec(t)), D(v.y, 3 if m == "spring" else 9, 17), D(v.y, 3 if m == "spring" else 9, 27))
    if m in ("summer", "winter"):
        s = -1 if m == "summer" else 1
        return seek(lambda t: s * dec(t), D(v.y, 6 if m == "summer" else 12, 16), D(v.y, 6 if m == "summer" else 12, 27))
    mon = int(v.m)
    if m == "dial":
        t = D(v.y, mon, 1) + (12 + lon / 15) * hour
        days = [t + i * 24 * hour for i in range(31) if (D(v.y, mon, 1) + i * 24 * hour).month == mon]
        return min(days, key=lambda t: abs(sun(t, lat, lon)["eqt"]))
    try:
        t = D(v.y, mon, v.d)
    except ValueError:
        raise CalcError("There is no such date.") from None
    if m == "noon":
        t += (12 + lon / 15) * hour
        for _ in range(6):
            h = sun(t, lat, lon)["lha"]
            t -= ((h + 180) % 360 - 180) / 15 / 1.0027 * hour
        return t
    need(0 <= v.ut < 24, "Universal time must be from 0 up to 24 hours.")
    return t + v.ut * hour


def compute(v, out):
    lat, lon, ost, odt = place(v)
    t = moment(v, lat, lon)
    s = sun(t, lat, lon)
    base = datetime.datetime(t.year, t.month, t.day)
    r = t + datetime.timedelta(milliseconds=500)
    f = lambda off: (r + off * hour).strftime("%H:%M:%S") + {-1: " (day before)", 1: " (next day)"}.get(((r + off * hour).date() - t.date()).days, "")
    out.main("Date", f"{t.day} {t.strftime('%B')} {t.year}")
    out.main("Universal time", f(0))
    out.main("Standard time", f(ost))
    out.main("Daylight-saving time", f(odt))
    out.heading("Position of the sun")
    out.main("Altitude", f"{fx(s['alt'])}\u00b0  =  {dms(s['alt'])}" + ("" if s["alt"] > -s["sd"] else "   (below the horizon)"))
    out.main("Azimuth", f"{fx(s['az'])}\u00b0  =  {dms(s['az'])}")
    out.value("Angle from overhead", f"{fx(90 - s['alt'])}\u00b0  =  {dms(90 - s['alt'])}")
    out.value("Declination", f"{fx(s['dec'])}\u00b0  =  {dms(s['dec'])}")
    out.value("Right ascension", f"{fx(s['ra'])} hr  =  {fx(15 * s['ra'])}\u00b0")
    out.value("Distance", f"{fx(s['dist'])} au  =  {s['dist'] * 92955807:,.0f} miles")
    out.value("Apparent radius", f"{fx(s['sd'])}\u00b0")
    e = s["eqt"]
    out.main("Equation of time", f"{fx(e, 1)} s  =  {'-' if e < 0 else ''}{int(abs(e) // 60)} min {abs(e) % 60:.0f} s   (dial {'slow' if e < 0 else 'fast'})")
    out.heading("Sunrise and sunset")
    a, b = riseset(t.date(), lat, lon)
    if a is None:
        up = sun(base + (12 + lon / 15) * hour, lat, lon)["alt"] > 0
        out.main("Today", "the sun does not set" if up else "the sun does not rise")
    else:
        rows = []
        for n, x in (("Sunrise", a), ("Sunset", b)):
            rows.append([n] + [(base + (x + o) * hour + datetime.timedelta(seconds=30)).strftime("%H:%M") for o in (0, ost, odt)])
        out.table(["", "Universal", "Standard", "Daylight saving"], rows, 0)
        out.main("Length of day", f"{int((b - a) % 24)} h {(b - a) % 1 * 60:.0f} min  =  {fx((b - a) % 24 / .24, 1)} % of the day")
    if s["alt"] > 0:
        out.heading("Shadows on a sundial")
        rows = []
        for n, g in (("Flat dial, upright gnomon", (0, 90, 0, 90)), ("Upright south-facing dial, level gnomon", (180, 0, 180, 0))):
            q = shadow(s["alt"], s["az"], *g)
            rows.append([n] + (["-"] * 4 if not q else ["-" if x is None else fx(x, 2) for x in q[:3]] + [fx(q[3], 3)]))
        out.table(["", "Alpha", "Beta", "Gamma", "Shadow / gnomon"], rows, 0)
    out.heading("For astronomers")
    out.value("Greenwich mean sidereal time", s["gmst"], "hr")
    out.value("Greenwich apparent sidereal time", s["gast"], "hr")
    out.value("Greenwich hour angle of Aries", s["ghaa"], "deg")
    out.value("Greenwich hour angle of sun", s["gha"], "deg")
    out.value("Local hour angle of sun", s["lha"], "deg")
    out.t, out.s = t, s


def draw(v, out):
    lat, lon, ost, odt = place(v)
    g = Drawing("The sky, with the sun's path that day")
    pos = lambda alt, az: ((90 - alt) / 90 * sind(az), (90 - alt) / 90 * cosd(az))
    g.circle(0, 0, 1, "#eaf3fa", INK, 1.6)
    for a in (30, 60):
        g.circle(0, 0, (90 - a) / 90, "", "#c5d5e2", .8)
        g.text(0, (90 - a) / 90, f"{a}\u00b0", dx=12, dy=-6, size=10, color=SOFT)
    for az, n in ((0, "N"), (90, "E"), (180, "S"), (270, "W")):
        g.line(0, 0, sind(az), cosd(az), "#c5d5e2", .8)
        g.text(1.07 * sind(az), 1.07 * cosd(az), n, bold=True)
    mid = out.t - ((out.s["lha"] + 180) % 360 - 180) / 15 * hour
    run = []
    for i in range(-144, 145):
        t = mid + i / 12 * hour
        s = sun(t, lat, lon)
        p = pos(s["alt"], s["az"]) if s["alt"] > 0 else None
        if p:
            run.append(p)
        if (p is None or i == 144) and len(run) > 1:
            g.path(run, TOOLINK, 2)
        if p is None:
            run = []
    off = round(ost * 2) / 2
    first = (mid - 12 * hour).replace(minute=0, second=0, microsecond=0) + (off % 1) * hour
    for i in range(1, 25):
        t = first + i * hour
        s = sun(t, lat, lon)
        if s["alt"] > 2:
            g.dot(*pos(s["alt"], s["az"]), 2.5, TOOLINK)
            g.text(*pos(s["alt"], s["az"]), str((t + off * hour).hour), dx=0, dy=12, size=10, color=SOFT)
    if out.s["alt"] > -1:
        p = pos(max(0, out.s["alt"]), out.s["az"])
        g.line(0, 0, *p, SOFT, 1, DASH)
        g.dot(*p, 10, "#f5b301")
    g.caption = "Looking down on you at the centre. Edge = horizon, centre = overhead. Hours are standard time."
    return g


dated = lambda v: v.mode in ("time", "noon")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
calc = Calculator(
    "Sun position and sundials",
    "Sun's position, sunrise and sunset, seasons and sundial corrections.",
    [Choice("mode", "Show the sun at", [("now", "The present moment"), ("time", "A date and time"), ("noon", "Solar noon on a date"), ("dial", "Sundial most nearly right in a month"),
                                        ("spring", "March equinox"), ("summer", "June solstice"), ("autumn", "September equinox"), ("winter", "December solstice")]),
     Int("d", "Day", lambda v: now().day, show=dated), Choice("m", "Month", [(str(i + 1), n) for i, n in enumerate(MONTHS)], lambda v: str(now().month), show=lambda v: dated(v) or v.mode == "dial"),
     Int("y", "Year", lambda v: now().year, show=lambda v: v.mode != "now"), Num("ut", "Universal time, in hours", lambda v: round(now().hour + now().minute / 60, 2), "hr", show=lambda v: v.mode == "time"),
     Data("data", "Latitude, longitude (west +), time offsets", "SUN.DAT", height=6)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
