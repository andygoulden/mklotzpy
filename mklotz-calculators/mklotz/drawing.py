"""Small dimensioned-drawing and chart toolkit.

Drawings are described in real-world units (y upwards) and fitted to whatever space is
available, so labels never need hand placement to stay on the page.  render() gives a flat list
of pixel primitives; the GUI paints them on a Tk canvas and the docs builder writes them as SVG.
"""
import math

from .util import fg

INK = "#1f2933"       # outlines
SOFT = "#66727f"      # secondary text, centre lines
GRID = "#e4e8ec"
DIM = "#1b64be"       # dimensions
PART = "#dde5ed"      # workpiece fill
PART2 = "#c3d0dc"
TOOL = "#fbe3d4"      # cutter / gauge fill
TOOLINK = "#c4511a"
WATER = "#cfe6fb"
HOLE = "#ffffff"
ACCENT = "#c4511a"
GOOD = "#008a17"
PAPER = "#ffffff"
# categorical order validated for colour-blind separation between neighbours
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]

DASH = (6, 4)
CENTRE = (12, 3, 3, 3)


def text_size(s, size, bold=False):
    lines = str(s).split("\n")
    return max(len(l) for l in lines) * size * (0.60 if bold else 0.56), size * 1.35 * len(lines)


def fit(s, size, w):
    """Break a title or caption into as many lines as it needs."""
    lines = [""]
    for word in s.split(" "):
        if lines[-1] and text_size(lines[-1] + " " + word, size)[0] * .92 > w:
            lines.append("")
        lines[-1] = (lines[-1] + " " + word).strip()
    return "\n".join(lines), len(lines)


class Drawing:
    def __init__(self, title="", equal=True, caption=""):
        self.title, self.equal, self.caption = title, equal, caption
        self.ops = []

    # ---- geometry (world units) -------------------------------------------
    def line(self, x1, y1, x2, y2, color=INK, width=1.6, dash=None, arrow=""):
        self.ops.append(("line", [(x1, y1), (x2, y2)], color, width, dash, arrow))

    def path(self, pts, color=INK, width=1.6, dash=None, arrow=""):
        pts = [(float(x), float(y)) for x, y in pts]
        if len(pts) > 1:
            self.ops.append(("line", pts, color, width, dash, arrow))

    def poly(self, pts, fill=PART, color=INK, width=1.6, dash=None):
        self.ops.append(("poly", [(float(x), float(y)) for x, y in pts], fill, color, width, dash))

    def rect(self, x1, y1, x2, y2, fill=PART, color=INK, width=1.6, dash=None):
        self.poly([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], fill, color, width, dash)

    def circle(self, x, y, r, fill="", color=INK, width=1.6, dash=None):
        self.ops.append(("circle", x, y, abs(r), fill, color, width, dash))

    def arc(self, x, y, r, a0, a1, color=INK, width=1.6, dash=None, arrow=""):
        self.path(self.arc_pts(x, y, r, a0, a1), color, width, dash, arrow)

    @staticmethod
    def arc_pts(x, y, r, a0, a1, n=None):
        n = n or max(2, int(abs(a1 - a0) / 3) + 1)
        return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                 y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

    def sector(self, x, y, r, a0, a1, fill=PART, color=INK, width=1.6, inner=0):
        pts = self.arc_pts(x, y, r, a0, a1)
        pts += self.arc_pts(x, y, inner, a1, a0) if inner else [(x, y)]
        self.poly(pts, fill, color, width)

    def axis(self, x1, y1, x2, y2):
        self.line(x1, y1, x2, y2, SOFT, 1, CENTRE)

    def cross(self, x, y, px=6, color=SOFT):
        self.ops.append(("cross", x, y, px, color))

    def dot(self, x, y, px=4, color=INK):
        self.ops.append(("dot", x, y, px, color))

    # ---- annotation (offsets in pixels) ------------------------------------
    def text(self, x, y, s, dx=0, dy=0, anchor="c", color=INK, size=12, bold=False, bg=None):
        """anchor: c, n, s, e, w, ne... = the part of the text that sits on the point."""
        self.ops.append(("text", x, y, str(s), dx, dy, anchor, color, size, bold, bg))

    def dim(self, x1, y1, x2, y2, s, off=0, color=DIM):
        """Dimension between two points, shifted `off` pixels to the left of the direction 1->2."""
        self.ops.append(("dim", x1, y1, x2, y2, str(s), off, color))

    def leader(self, x, y, s, dx=30, dy=-30, color=DIM):
        """Arrow to a point from a label placed (dx, dy) pixels away (dy negative = up)."""
        self.ops.append(("leader", x, y, str(s), dx, dy, color))

    def angle(self, x, y, a0, a1, s, px=42, color=DIM):
        """Angle arc centred on x,y from a0 to a1 degrees, drawn `px` pixels out."""
        self.ops.append(("angle", x, y, a0, a1, str(s), px, color))

    # ---- rendering ----------------------------------------------------------
    def _bounds(self):
        xs, ys = [], []
        for o in self.ops:
            k = o[0]
            if k in ("line", "poly"):
                xs += [p[0] for p in o[1]]
                ys += [p[1] for p in o[1]]
            elif k == "circle":
                xs += [o[1] - o[3], o[1] + o[3]]
                ys += [o[2] - o[3], o[2] + o[3]]
            elif k == "dim":
                xs += [o[1], o[3]]
                ys += [o[2], o[4]]
            else:
                xs.append(o[1])
                ys.append(o[2])
        if not xs:
            return 0, 0, 1, 1
        return min(xs), min(ys), max(xs), max(ys)

    def render(self, w, h, k=1.0):
        x0, y0, x1, y1 = self._bounds()
        bw, bh = max(x1 - x0, 1e-12), max(y1 - y0, 1e-12)
        if bw < bh * 1e-6: bw = bh * 1e-6
        if bh < bw * 1e-6: bh = bw * 1e-6
        top = 26 * k if self.title else 0
        cap, rows = fit(self.caption, 11 * k, w - 12 * k) if self.caption else ("", 0)
        bot = (7 + 15 * rows) * k if rows else 0
        pad = 14 * k
        m = [pad, pad + top, pad, pad + bot]           # left, top, right, bottom
        prims = []
        for _ in range(6):
            aw, ah = max(w - m[0] - m[2], 40), max(h - m[1] - m[3], 40)
            sx, sy = aw / bw, ah / bh
            if self.equal:
                sx = sy = min(sx, sy)
            cx = m[0] + (aw - bw * sx) / 2 - x0 * sx
            cy = m[1] + (ah - bh * sy) / 2 + y1 * sy
            f = lambda x, y: (cx + x * sx, cy - y * sy)
            prims = self._prims(f, sx, sy, k)
            l, t, r, b = _extent(prims)
            over = [pad / 2 - l, (pad / 2 + top) - t, r - (w - pad / 2), b - (h - pad / 2 - bot)]
            if max(over) <= 0.5:
                break
            m = [a + max(0, o) for a, o in zip(m, over)]
            if m[0] + m[2] > 0.8 * w or m[1] + m[3] > 0.85 * h:
                break
        if self.title:
            prims.append(("text", w / 2, 15 * k, self.title, INK, 13 * k, "c", True, None))
        if self.caption:
            prims.append(("text", w / 2, h - (4 + 7.5 * rows) * k, cap, SOFT, 11 * k, "c", False, None))
        return prims

    def _prims(self, f, sx, sy, k):
        out = []
        dash = lambda d: tuple(x * k for x in d) if d else None
        for o in self.ops:
            t = o[0]
            if t == "line":
                out.append(("line", [f(*p) for p in o[1]], o[2], o[3] * k, dash(o[4]), o[5]))
            elif t == "poly":
                out.append(("poly", [f(*p) for p in o[1]], o[2], o[3], o[4] * k, dash(o[5])))
            elif t == "circle":
                x, y = f(o[1], o[2])
                out.append(("oval", x - o[3] * sx, y - o[3] * sy, x + o[3] * sx, y + o[3] * sy,
                            o[4], o[5], o[6] * k, dash(o[7])))
            elif t == "cross":
                x, y = f(o[1], o[2])
                p = o[3] * k
                out.append(("line", [(x - p, y), (x + p, y)], o[4], k, None, ""))
                out.append(("line", [(x, y - p), (x, y + p)], o[4], k, None, ""))
            elif t == "dot":
                x, y = f(o[1], o[2])
                p = o[3] * k
                out.append(("oval", x - p, y - p, x + p, y + p, o[4], PAPER, 1.5 * k, None))
            elif t == "text":
                x, y = f(o[1], o[2])
                out.append(("text", x + o[4] * k, y + o[5] * k, o[3], o[7], o[8] * k, o[6], o[9], o[10]))
            elif t == "leader":
                x, y = f(o[1], o[2])
                tx, ty = x + o[4] * k, y + o[5] * k
                out.append(("line", [(tx, ty), (x, y)], o[6], 1.1 * k, None, "last"))
                anc = "w" if o[4] > 8 else "e" if o[4] < -8 else ("s" if o[5] < 0 else "n")
                ox = 4 * k if anc == "w" else -4 * k if anc == "e" else 0
                out.append(("text", tx + ox, ty, o[3], o[6], 12 * k, anc, False, None))
            elif t == "dim":
                self._dim(out, f(o[1], o[2]), f(o[3], o[4]), o[5], o[6] * k, o[7], k)
            elif t == "angle":
                x, y = f(o[1], o[2])
                r = o[6] * k
                pts = [(x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)))
                       for a in (o[3] + (o[4] - o[3]) * i / 24 for i in range(25))]
                out.append(("line", pts, o[7], 1.1 * k, None, "both" if abs(o[4] - o[3]) * r > 900 * k else ""))
                a = math.radians((o[3] + o[4]) / 2)
                tw, th = text_size(o[5], 12 * k)
                d = r + 5 * k + abs(math.cos(a)) * tw / 2 + abs(math.sin(a)) * th / 2
                out.append(("text", x + d * math.cos(a), y - d * math.sin(a), o[5], o[7], 12 * k, "c", False, None))
        return out

    @staticmethod
    def _dim(out, p, q, s, off, color, k):
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1e-9
        ux, uy = dx / L, dy / L
        nx, ny = uy, -ux                              # left of travel, on screen
        a = (p[0] + nx * off, p[1] + ny * off)
        b = (q[0] + nx * off, q[1] + ny * off)
        if off:
            e = math.copysign(5 * k, off)
            for s0, s1 in ((p, a), (q, b)):
                out.append(("line", [(s0[0] + nx * e * .6, s0[1] + ny * e * .6), (s1[0] + nx * e, s1[1] + ny * e)],
                            color, 0.8 * k, None, ""))
        tw, th = text_size(s, 12 * k)
        along = abs(ux) * tw + abs(uy) * th
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if L > 22 * k:
            out.append(("line", [a, b], color, 1.1 * k, None, "both"))
        else:                                         # too tight: arrows from outside
            t = 18 * k
            out.append(("line", [(a[0] - ux * t, a[1] - uy * t), a], color, 1.1 * k, None, "last"))
            out.append(("line", [(b[0] + ux * t, b[1] + uy * t), b], color, 1.1 * k, None, "last"))
        if L > along + 26 * k:
            out.append(("text", mx, my, s, color, 12 * k, "c", False, PAPER))
        else:                                         # label beside the line
            side = -1 if off < 0 else 1
            d = 5 * k + abs(nx) * tw / 2 + abs(ny) * th / 2
            out.append(("text", mx + side * nx * d, my + side * ny * d, s, color, 12 * k, "c", False, None))


def _anchor_box(x, y, s, size, anchor, bold):
    w, h = text_size(s, size, bold)
    l = x if "w" in anchor else x - w if "e" in anchor else x - w / 2
    t = y if "n" in anchor else y - h if "s" in anchor else y - h / 2
    return l, t, l + w, t + h


def _extent(prims):
    L, T, R, B = [], [], [], []
    for p in prims:
        if p[0] in ("line", "poly"):
            xs = [q[0] for q in p[1]]
            ys = [q[1] for q in p[1]]
            b = (min(xs), min(ys), max(xs), max(ys))
        elif p[0] == "oval":
            b = p[1:5]
        else:
            b = _anchor_box(p[1], p[2], p[3], p[5], p[6], p[7])
        L.append(b[0]); T.append(b[1]); R.append(b[2]); B.append(b[3])
    return (min(L), min(T), max(R), max(B)) if L else (0, 0, 1, 1)


def nice_ticks(a, b, n=6):
    if not (math.isfinite(a) and math.isfinite(b)):
        return [0, 1]
    if b - a < 1e-12 * max(1, abs(a)):
        a, b = a - 0.5 * (abs(a) or 1), b + 0.5 * (abs(b) or 1)
    raw = (b - a) / max(n, 1)
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw * 0.999)
    i0, i1 = math.floor(a / step + 1e-9), math.ceil(b / step - 1e-9)
    return [round(i * step, 12) for i in range(i0, i1 + 1)]


class Chart:
    """Line/point chart with one y axis, recessive grid, legend and hover read-out."""

    def __init__(self, title="", x="", y="", xticks=None, pad_y=True):
        self.title, self.xlabel, self.ylabel = title, x, y
        self.series, self.marks, self.xticks = [], [], xticks
        self.box = None

    def line(self, xs, ys, name="", color=None, dash=None):
        self._add("line", xs, ys, name, color, dash)

    def points(self, xs, ys, name="", color=None):
        self._add("points", xs, ys, name, color, None)

    def _add(self, kind, xs, ys, name, color, dash):
        pts = [(float(x), float(y)) for x, y in zip(xs, ys) if y is not None and math.isfinite(y)]
        self.series.append((kind, pts, name, color or SERIES[len(self.series) % len(SERIES)], dash))

    def vline(self, x, label=""):
        self.marks.append(("v", x, label))

    def hline(self, y, label=""):
        self.marks.append(("h", y, label))

    def render(self, w, h, k=1.0):
        pts = [p for s in self.series for p in s[1]]
        if not pts:
            return []
        xs = [p[0] for p in pts] + [m[1] for m in self.marks if m[0] == "v"]
        ys = [p[1] for p in pts] + [m[1] for m in self.marks if m[0] == "h"]
        xt = self.xticks or nice_ticks(min(xs), max(xs), max(3, int(w / (95 * k))))
        yt = nice_ticks(min(ys), max(ys), max(3, int(h / (55 * k))))
        xa, xb, ya, yb = min(xt[0], min(xs)), max(xt[-1], max(xs)), yt[0], yt[-1]
        if not self.xticks:
            xt = [t for t in xt]
        named = [s for s in self.series if s[2]]
        legend = len(named) > 1
        fs = 11 * k
        l = 20 * k + max(text_size(fg(t), fs)[0] for t in yt)
        t = (30 * k if self.title else 10 * k) + (20 * k if legend else 0) + (16 * k if self.ylabel else 0)
        r, b = w - 24 * k, h - (44 * k if self.xlabel else 26 * k)
        if r - l < 30 * k or b - t < 30 * k:
            return []
        X = lambda x: l + (x - xa) / (xb - xa) * (r - l)
        Y = lambda y: b - (y - ya) / (yb - ya) * (b - t)
        self.box = (l, t, r, b, xa, xb, ya, yb)
        out = []
        for v in yt:
            out.append(("line", [(l, Y(v)), (r, Y(v))], GRID if v else "#b8c1ca", k, None, ""))
            out.append(("text", l - 7 * k, Y(v), fg(v), SOFT, fs, "e", False, None))
        for v in xt:
            out.append(("line", [(X(v), b), (X(v), b + 4 * k)], "#b8c1ca", k, None, ""))
            out.append(("text", X(v), b + 7 * k, fg(v), SOFT, fs, "n", False, None))
        for m in self.marks:
            if m[0] == "v":
                out.append(("line", [(X(m[1]), t), (X(m[1]), b)], SOFT, k, DASH, ""))
                right = X(m[1]) < (l + r) / 2
                out.append(("text", X(m[1]) + (5 if right else -5) * k, t + 2 * k, m[2], SOFT, fs, "nw" if right else "ne", False, None))
            else:
                out.append(("line", [(l, Y(m[1])), (r, Y(m[1]))], SOFT, k, DASH, ""))
                out.append(("text", r, Y(m[1]) - 2 * k, m[2], SOFT, fs, "se", False, None))
        for kind, p, name, color, dash in self.series:
            q = [(X(a), Y(c)) for a, c in p]
            if kind == "line" and len(q) > 1:
                out.append(("line", q, color, 2 * k, dash, ""))
            else:
                for x, y in q:
                    out.append(("oval", x - 4.5 * k, y - 4.5 * k, x + 4.5 * k, y + 4.5 * k, color, PAPER, 1.5 * k, None))
        if self.title:
            out.append(("text", w / 2, 15 * k, self.title, INK, 13 * k, "c", True, None))
        yy = 30 * k if self.title else 10 * k
        if legend:
            x = l
            for kind, p, name, color, dash in named:
                out.append(("line", [(x, yy + 8 * k), (x + 18 * k, yy + 8 * k)], color, 3 * k, dash, ""))
                out.append(("text", x + 24 * k, yy + 8 * k, name, INK, fs, "w", False, None))
                x += 40 * k + text_size(name, fs)[0]
            yy += 20 * k
        if self.ylabel:
            out.append(("text", l, yy + 6 * k, self.ylabel, SOFT, fs, "w", False, None))
        if self.xlabel:
            out.append(("text", (l + r) / 2, h - 12 * k, self.xlabel, SOFT, fs, "c", False, None))
        return out

    def probe(self, px, py):
        """Nearest data under a mouse position: (x_pixel, text, [(x,y,color)...]) or None."""
        if not self.box:
            return None
        l, t, r, b, xa, xb, ya, yb = self.box
        if not (l - 4 <= px <= r + 4 and t - 4 <= py <= b + 4):
            return None
        wx = xa + (px - l) / (r - l) * (xb - xa)
        lines, dots, snap = [], [], None
        for kind, pts, name, color, dash in self.series:
            if not pts:
                continue
            p = min(pts, key=lambda q: abs(q[0] - (snap if snap is not None else wx)))
            snap = p[0] if snap is None else snap
            lines.append(f"{name or self.ylabel or 'y'}: {fg(p[1], 5)}")
            dots.append((l + (p[0] - xa) / (xb - xa) * (r - l), b - (p[1] - ya) / (yb - ya) * (b - t), color))
        if not dots:
            return None
        return dots[0][0], f"{self.xlabel or 'x'}: {fg(snap, 5)}\n" + "\n".join(lines), dots


# ---- SVG back end (used for the Markdown documentation) -----------------------
def to_svg(drawing, w=640, h=400):
    from xml.sax.saxutils import escape
    n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="Segoe UI, Arial, sans-serif"><rect width="{w}" height="{h}" fill="#ffffff"/>']

    def head(p, q, c, width):
        a = math.atan2(q[1] - p[1], q[0] - p[0])
        s = 8
        pts = [(q[0], q[1])] + [(q[0] - s * math.cos(a + d), q[1] - s * math.sin(a + d)) for d in (.33, -.33)]
        return f'<polygon points="{" ".join(n(x) + "," + n(y) for x, y in pts)}" fill="{c}"/>'

    for p in drawing.render(w, h, 1.0):
        if p[0] == "line":
            _, pts, c, wd, dash, arrow = p
            d = f' stroke-dasharray="{",".join(n(x) for x in dash)}"' if dash else ""
            out.append(f'<polyline points="{" ".join(n(x) + "," + n(y) for x, y in pts)}" fill="none" '
                       f'stroke="{c}" stroke-width="{n(wd)}"{d}/>')
            if arrow in ("last", "both"): out.append(head(pts[-2], pts[-1], c, wd))
            if arrow in ("first", "both"): out.append(head(pts[1], pts[0], c, wd))
        elif p[0] == "poly":
            _, pts, fill, c, wd, dash = p
            d = f' stroke-dasharray="{",".join(n(x) for x in dash)}"' if dash else ""
            out.append(f'<polygon points="{" ".join(n(x) + "," + n(y) for x, y in pts)}" fill="{fill or "none"}" '
                       f'stroke="{c or "none"}" stroke-width="{n(wd)}"{d}/>')
        elif p[0] == "oval":
            _, x0, y0, x1, y1, fill, c, wd, dash = p
            d = f' stroke-dasharray="{",".join(n(x) for x in dash)}"' if dash else ""
            out.append(f'<ellipse cx="{n((x0 + x1) / 2)}" cy="{n((y0 + y1) / 2)}" rx="{n((x1 - x0) / 2)}" '
                       f'ry="{n((y1 - y0) / 2)}" fill="{fill or "none"}" stroke="{c or "none"}" stroke-width="{n(wd)}"{d}/>')
        else:
            _, x, y, s, c, size, anc, bold, bg = p
            l, t, r, b = _anchor_box(x, y, s, size, anc, bold)
            if bg:
                out.append(f'<rect x="{n(l - 2)}" y="{n(t)}" width="{n(r - l + 4)}" height="{n(b - t)}" fill="{bg}"/>')
            a, tx = ("start", l) if "w" in anc else ("end", r) if "e" in anc else ("middle", (l + r) / 2)
            for i, ln in enumerate(str(s).split("\n")):
                out.append(f'<text x="{n(tx)}" y="{n(t + size * (1.02 + 1.35 * i))}" font-size="{n(size)}" fill="{c}" '
                           f'text-anchor="{a}"{" font-weight=" + chr(34) + "600" + chr(34) if bold else ""}>{escape(ln)}</text>')
    out.append("</svg>")
    return "\n".join(out)
