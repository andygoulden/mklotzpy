"""
Depth of thread for screwcutting on the lathe, for every combination of sharp and flat crests and
roots, both straight in and along a compound slide set over at an angle.

### How it works

The height of a sharp V thread is `H = P / (2 tan(A/2))`, or `0.866 P` for 60° threads. The American
National / Unified flats remove part of it:

| Crest | Root | Depth |
|---|---|---|
| sharp | sharp | H |
| flat | flat | 5/8 H |
| sharp | flat | 3/4 H |
| flat | sharp | 7/8 H |

When feeding with the compound set at angle `C`, the slide must move `depth / cos C`. For thread angles
other than 60° the flats may not follow these proportions, so use only the sharp-sharp figure.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(0 < v.ta < 180 and v.tpi > 0 and 0 <= v.rang < 90, "Check the thread angle, pitch and compound angle.")
    p, c = 1 / v.tpi, cosd(v.rang)
    h = 0.5 * p / tand(v.ta / 2)
    out.value("Pitch", p, "in/thread", 5)
    rows = [("Sharp crest - sharp root", h), ("Flat crest - flat root", 0.625 * h),
            ("Sharp crest - flat root", 0.75 * h), ("Flat crest - sharp root", 0.875 * h)]
    out.table(["Depth of thread", "Straight in (in)", f"Compound at {fg(v.rang)} deg (in)"], [(n, d, d / c) for n, d in rows], 5)
    out.value("Double depth, sharp crest - sharp root", 2 * h, "in", 5)
    if v.ta != 60:
        out.warn("Only the sharp-sharp figures are certain for thread angles other than 60 deg, unless the "
                 "flats are defined as in the American National form.")
    else:
        out.value("Major diameter less pitch diameter (P/8 crest)", 2 * (3 / 16) * p / tand(30), "in")
    whole = abs(v.tpi - round(v.tpi)) < 1e-9
    out.main("Threading dial", "any odd-numbered line" if not whole else "any numbered line" if round(v.tpi) % 2 else "any line")
    out.h, out.p = h, p


def draw(v, out):
    g = Drawing("Thread form")
    p, h, t = out.p, out.h, tand(v.ta / 2)
    cf, rf = h / 8, h / 4                      # truncation at crest and root
    sharp, flat = [], []
    for i in range(3):
        x = i * p
        sharp += [(x, 0), (x + p / 2, h)]
        flat += [(x, rf), (x + rf * t, rf), (x + p / 2 - cf * t, h - cf), (x + p / 2 + cf * t, h - cf), (x + p - rf * t, rf)]
    sharp.append((3 * p, 0))
    flat.append((3 * p, rf))
    g.poly(flat + [(3 * p, -0.35 * h), (0, -0.35 * h)])
    g.path(sharp, TOOLINK, 1.2, DASH)
    g.dim(3 * p, 0, 3 * p, h, f"sharp {fx(h)}", -22)
    g.dim(0, rf, 0, h - cf, f"flat {fx(.625 * h)}", 22)
    g.dim(p / 2, h, 1.5 * p, h, f"pitch {fx(p)}", 18)
    g.angle(p, 0, 90 - v.ta / 2, 90 + v.ta / 2, f"{fg(v.ta)}°", 46)
    return g


calc = Calculator(
    "Depth of thread",
    "Thread depth for sharp and flat crests and roots, straight in or along the compound.",
    [Num("ta", "Thread angle", 60.0, "deg"), Num("tpi", "Threads per inch", 20.0, "tpi"),
     Num("rang", "Compound rest angle", 29.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
