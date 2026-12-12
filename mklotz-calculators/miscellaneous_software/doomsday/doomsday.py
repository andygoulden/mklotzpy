"""
Find the day of the week for any date, and learn how to do it in your head.

### The trick

John Conway's *Doomsday* method rests on the fact that certain easy dates always share the same day of the week in any one year. That day is the year's *doomsday*:

* 4/4, 6/6, 8/8, 10/10 and 12/12
* 5/9, 9/5, 7/11 and 11/7 ("I work from 9 to 5 in the 7-11")
* the last day of February, and 3/7
* in January, 1/31, or 1/25 in a leap year (Conway himself used 1/3 and 1/4)

So if you remember one day of the week for the year, you can count from the nearest of these dates to any other. Dates here are month/day.

### How it works

The doomsday of the century's first year is Tuesday, Sunday, Friday or Wednesday, repeating every 400 years (2000 is Tuesday). Add the number of dozens in the last two digits of the year, the remainder, and the number of fours in the remainder.

The Julian day number, used by astronomers, counts days from 1 January 4713 BC. Dates before the change to the Gregorian calendar (1752 in Britain and America, 1582 in Rome) are taken to be in the Julian calendar, where the day is worked out from the day number instead.
Enter BC years as negative numbers.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import datetime

DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
CHANGE = {"uk": 2361222, "rome": 2299161}


def number(m, d, y, change):
    """Julian day number; y < 0 means BC (there was no year 0)."""
    y += y < 0
    if m < 3:
        m, y = m + 12, y - 1
    j = 1461 * (y + 4716) // 4 + 153 * (m + 1) // 5 + d - 1524
    g = j + 2 - y // 100 + y // 400
    return g if g >= change else j


def date(jd, change):
    """Month, day, year from Julian day number."""
    a = jd
    if jd >= change:
        b = int((jd - 1867216.25) / 36524.25)
        a = jd + 1 + b - b // 4
    b = a + 1524
    c = (20 * b - 2442) // 7305
    d = 1461 * c // 4
    e = 10000 * (b - d) // 306001
    m = e - 1 if e < 14 else e - 13
    y = c - 4716 if m > 2 else c - 4715
    return m, b - d - 306001 * e // 10000, y if y > 0 else y - 1


def compute(v, out):
    ch = CHANGE[v.cal]
    m, d, y = int(v.m), v.d, v.y
    need(y != 0, "There was no year 0: 1 BC was followed by 1 AD.")
    need(-4712 <= y <= 9999, "The year must be between -4712 (4712 BC) and 9999.")
    jd = number(m, d, y, ch)
    need(1 <= d <= 31 and date(jd, ch) == (m, d, y), f"There is no {d} {MONTHS[m - 1]} in that year"
         + (" (the calendar skipped some days then)." if abs(jd - ch) < 15 else "."))
    dow = (jd + 1) % 7
    out.main("Day of the week", DAYS[dow])
    out.value("Day of the year", jd - number(1, 1, y, ch) + 1)
    out.value("Julian day number", jd)
    out.info = None
    if jd >= ch:
        c, q, r = {0: 2, 1: 0, 2: 5, 3: 3}[y // 100 % 4], y % 100 // 12, y % 100 % 12
        dd = (c + q + r + r // 4) % 7
        leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
        k = [25 if leap else 31, 29 if leap else 28, 7, 4, 9, 6, 11, 8, 5, 10, 7, 12][m - 1]
        out.heading("The Doomsday method")
        out.value(f"Doomsday for {y // 100 * 100}", DAYS[c])
        out.value("Add dozens, remainder and fours", f"{q} + {r} + {r // 4} = {q + r + r // 4}")
        out.main(f"Doomsday for {y}", DAYS[dd])
        out.value(f"Doomsday date in {MONTHS[m - 1]}", k)
        n = d - k
        out.value(f"From there to the {d}{'th' if 10 < d < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(d % 10, 'th')}", f"{abs(n)} day{'s' if abs(n) != 1 else ''} {'later' if n > 0 else 'earlier'}" if n else "same day")
        out.info = (dd, k)
    out.jd, out.dow = jd, dow


def draw(v, out):
    m, y, ch = int(v.m), v.y, CHANGE[v.cal]
    jd = out.jd - v.d + 1
    while date(jd, ch)[0] != m:
        jd += 1
    g = Drawing(f"{MONTHS[m - 1]} {abs(y)}{' BC' if y < 0 else ''}")
    for i, n in enumerate(DAYS):
        g.text(i, .9, n[:3], size=12, color=DIM if i not in (0, 6) else SOFT)
    row = 0
    while True:
        mm, d, yy = date(jd, ch)
        if mm != m:
            break
        c = (jd + 1) % 7
        hit, doom = d == v.d, out.info and d % 7 == out.info[1] % 7
        g.rect(c - .46, -row - .4, c + .46, -row + .4, TOOL if hit else "#ffffff", TOOLINK if hit else GRID, 2 if hit else 1)
        g.text(c, -row, str(d), size=14, bold=hit or (out.info and d == out.info[1]), color=ACCENT if doom else INK)
        jd += 1
        row += c == 6
    if out.info:
        g.caption = f"Doomsdays ({DAYS[out.info[0]]}s) are in colour; the one to remember is the {out.info[1]}{'th' if 10 < out.info[1] < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(out.info[1] % 10, 'th')}"
    return g


today = datetime.date.today
calc = Calculator(
    "Day of the week",
    "Day of the week for any date, by the Doomsday method.",
    [Int("d", "Day", lambda v: today().day), Choice("m", "Month", [(str(i + 1), n) for i, n in enumerate(MONTHS)], lambda v: str(today().month)),
     Int("y", "Year", lambda v: today().year, help="Negative for BC"), Choice("cal", "Calendar changed in", [("uk", "1752 (Britain and America)"), ("rome", "1582 (Rome)")])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
