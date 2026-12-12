"""
A scientific calculator for people who prefer *Reverse Polish Notation*, as used by Hewlett-Packard: enter the numbers first, then say what to do with them. There is no equals key, and you never need brackets.

To add 3 and 4, press `3` `Enter` `4` `+`. To work out (3 + 4) × (5 + 6), press `3` `Enter` `4` `+` `5` `Enter` `6` `+` `*`.

### The stack

Numbers are kept in a stack of four registers: X (the one you are working on), Y, Z and T. Entering a number pushes the others up. Operations such as `+` use X and Y and leave the answer in X. Click any register to swap it with X. *Last x* brings back the previous X after a mistake, and *Undo* puts everything back as it was.

### Keys

* Digits, `.` and `E` enter a number; `'` or `=` changes its sign; Backspace and Delete correct it
* `Enter` pushes the number, and `+ - * /` do the obvious
* `P` is pi, `I` is 1/x, `L` is last x, `S` clears the stack, `U` is undo and `X` clears X
* Up and down arrows roll the stack, and End swaps X and Y
* Left and right arrows show fewer or more decimal places; Home goes back to 2; `Z` switches to showing all the digits that matter

### Display

`FIX` shows a fixed number of places, `ENG` uses powers of 1000 and `SCI` is scientific notation. Very large and small numbers switch to `ENG` on their own. Whole numbers are also shown in hexadecimal, octal and binary, and you can enter numbers in those bases.

*RSS* is `sqrt(x² + y²)` and *unRSS* is `sqrt(y² - x²)`. *Swap* exchanges the whole calculator with a second one, for side calculations.

### Without the window

Run `python rpc.py "keys=3 enter 4 + 5 *"` to use it in a script. The words are the same as on the buttons: try `sin`, `sqrt`, `pi` or `y^x`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


BASES = {"dec": 10, "hex": 16, "oct": 8, "bin": 2}
TEMP = ["\u00b0F", "\u00b0C", "\u00b0R", "K"]
WEIGHT = {"oz": .45359237 / 16, "lb": .45359237, "g": .001, "kg": 1.0}
LENGTH = {"in": .0254, "ft": .3048, "yd": .9144, "mi": 1609.344, "mm": .001, "cm": .01, "m": 1.0, "km": 1000.0}


def warm(x, a, b):
    c = {"\u00b0F": (x - 32) / 1.8, "\u00b0C": x, "\u00b0R": x / 1.8 - 273.15, "K": x - 273.15}[a]
    need(c >= -273.15 - 1e-9, "That is below absolute zero.")
    return {"\u00b0F": 1.8 * c + 32, "\u00b0C": c, "\u00b0R": 1.8 * (c + 273.15), "K": c + 273.15}[b]


def whole(x, limit=0xffffffff):
    need(x == int(x) and abs(x) <= limit, "This needs whole numbers no larger than FFFFFFFF.")
    return int(x)


def signed(n):
    """Keep bitwise results in 32 bits, as the original did."""
    n &= 0xffffffff
    return n - (1 << 32) if n >= 1 << 31 else n


def fact(x):
    need(x == int(x) and 0 <= x <= 170, "Factorials need a whole number from 0 to 170.")
    return float(math.factorial(int(x)))


# name: (numbers used, function).  x is the first number, y the second.
OPS = {
    "+": (2, lambda x, y: y + x), "-": (2, lambda x, y: y - x), "*": (2, lambda x, y: y * x), "/": (2, lambda x, y: y / x), "x/y": (2, lambda x, y: x / y),
    "1/x": (1, lambda x: 1 / x), "x^2": (1, lambda x: x * x), "sqrt": (1, lambda x: math.sqrt(x)), "x!": (1, fact),
    "rss": (2, lambda x, y: math.hypot(x, y)), "unrss": (2, lambda x, y: math.sqrt(abs(y * y - x * x))),
    "frac": (1, lambda x: math.modf(x)[0]), "int": (1, lambda x: math.modf(x)[1]), "mod": (2, lambda x, y: math.fmod(y, x)), "floor": (1, lambda x: float(math.floor(x))), "ceil": (1, lambda x: float(math.ceil(x))),
    "gcd": (2, lambda x, y: float(math.gcd(whole(x, 1e15), whole(y, 1e15)))), "lcm": (2, lambda x, y: float(math.lcm(whole(x, 1e15), whole(y, 1e15)))),
    "e^x": (1, math.exp), "10^x": (1, lambda x: 10.0 ** x), "2^x": (1, lambda x: 2.0 ** x), "y^x": (2, lambda x, y: y ** x), "y^(1/x)": (2, lambda x, y: y ** (1 / x)),
    "ln": (1, math.log), "log": (1, math.log10), "log2": (1, math.log2), "ylogx": (2, lambda x, y: math.log(y) / math.log(x)),
    "and": (2, lambda x, y: float(signed(whole(y) & whole(x)))), "or": (2, lambda x, y: float(signed(whole(y) | whole(x)))), "xor": (2, lambda x, y: float(signed(whole(y) ^ whole(x)))), "not": (1, lambda x: float(signed(~whole(x)))),
    ">rad": (1, lambda x: x * RPD), ">deg": (1, lambda x: x * DPR)}


class RPN:
    def __init__(self):
        self.s, self.last, self.mem = [0.0] * 4, 0.0, 0.0            # s = [x, y, z, t]
        self.other, self.old, self.entry = ([0.0] * 4, 0.0, 0.0), None, ""
        self.mode, self.places, self.full, self.base, self.rad = "fix", 2, False, 10, False

    # ---- entering numbers --------------------------------------------------
    def key(self, c):
        """One character of a number being typed. Returns False if it can't be part of one."""
        c = c.upper()
        if c in "0123456789ABCDEF"[:self.base]:
            self.entry += c
        elif self.base == 10 and c == "." and "." not in self.entry and "E" not in self.entry:
            self.entry += c
        elif self.base == 10 and c == "E" and self.entry and "E" not in self.entry:
            self.entry += c
        elif self.base == 10 and c == "-" and self.entry.endswith("E"):
            self.entry += c
        else:
            return False
        return True

    def value(self):
        t = self.entry
        try:
            return float(int(t, self.base)) if self.base != 10 else float(t.rstrip("E-.") if t[-1] in "E-." else t)
        except (ValueError, OverflowError):
            raise CalcError("That is not a number.") from None

    def push(self, x):
        self.s = [x] + self.s[:3]

    def enter(self):
        self.save()
        self.push(self.value() if self.entry else self.s[0])
        self.entry = ""

    def save(self):
        self.old = (self.s[:], self.last, self.mem)
        self.last = self.s[0]

    # ---- operations ----------------------------------------------------------
    def do(self, op):
        s = self.s
        if op == "enter":
            return self.enter()
        if op == "chs" and self.entry:
            self.entry = self.entry[1:] if self.entry.startswith("-") else "-" + self.entry
            return None
        if op == "undo":
            if self.entry:
                self.entry = ""
            elif self.old:
                self.s, self.last, self.mem = self.old[0][:], self.old[1], self.old[2]
            return None
        if self.entry:
            self.enter()
            s = self.s
        k = 1.0 if self.rad else RPD
        x, y = s[0], s[1]
        new, last, mem = None, None, self.mem
        try:
            if op in OPS:
                n, f = OPS[op]
                r = f(x) if n == 1 else f(x, y)
                new = [r] + s[1:] if n == 1 else [r, s[2], s[3], s[3]]
            elif op in ("sin", "cos", "tan"):
                new = [getattr(math, op)(x * k)] + s[1:]
            elif op in ("asin", "acos", "atan"):
                new = [getattr(math, op)(x) / k] + s[1:]
            elif op == "atan2":
                new = [(math.atan2(y, x) if x or y else 0.0) / k, s[2], s[3], s[3]]
            elif op == ">polar":
                new = [math.hypot(x, y), (math.atan2(y, x) if x or y else 0.0) / k] + s[2:]
            elif op == ">rect":
                new = [x * math.cos(y * k), x * math.sin(y * k)] + s[2:]
            elif op == "split":
                new = [math.modf(x)[0], math.modf(x)[1], s[1], s[2]]
            elif op == "round":
                new = [round(x, self.places)] + s[1:]
            elif op in ("pi", "e"):
                new = [math.pi if op == "pi" else math.e] + s[:3]
            elif op == "lastx":
                new, last = [self.last] + s[:3], self.last
            elif op == "chs":
                new = [-x] + s[1:]
            elif op == "up":
                new, last = [s[3]] + s[:3], self.last
            elif op == "down":
                new, last = s[1:] + [s[0]], self.last
            elif op == "xy":
                new, last = [y, x] + s[2:], self.last
            elif op == "xz":
                new, last = [s[2], y, x, s[3]], self.last
            elif op == "xt":
                new, last = [s[3], y, s[2], x], self.last
            elif op == "xl":
                new, last = [self.last] + s[1:], x
            elif op == "xm":
                new, mem = [mem] + s[1:], x
            elif op in ("sto", "sto+", "sto-", "sto*", "sto/"):
                new = s[:]
                mem = {"": lambda: x, "+": lambda: mem + x, "-": lambda: mem - x, "*": lambda: mem * x, "/": lambda: mem / x}[op[3:]]()
            elif op == "rcl":
                new = [mem] + s[:3]
            elif op in ("rcl+", "rcl-", "rcl*", "rcl/"):
                new = [{"+": lambda: x + mem, "-": lambda: x - mem, "*": lambda: x * mem, "/": lambda: x / mem}[op[3]]()] + s[1:]
            elif op == "clx":
                new, last = [0.0] + s[1:], self.last
            elif op == "clstack":
                new, last = [0.0] * 4, self.last
            elif op == "clmem":
                new, mem, last = s[:], 0.0, self.last
            elif op == "clall":
                new, mem, last = [0.0] * 4, 0.0, 0.0
            elif op == "swapx":
                o = self.other
                new, last = [o[0][0]] + s[1:], self.last
                self.other = ([x] + o[0][1:], o[1], o[2])
            elif op == "swap":
                o, self.other = self.other, (s[:], self.last, self.mem)
                new, last, mem = o[0][:], o[1], o[2]
            else:
                raise CalcError(f"“{op}” is not one of the keys.")
            need(all(isinstance(r, (int, float)) and math.isfinite(r) for r in new + [mem]), "The answer is too large or is not a real number.")
        except ZeroDivisionError:
            raise CalcError("You cannot divide by zero.") from None
        except OverflowError:
            raise CalcError("The answer is too large.") from None
        except ValueError:
            raise CalcError("That cannot be done with this number.") from None
        self.save()
        self.s, self.mem = [float(r) for r in new], float(mem)
        if last is not None:
            self.last = last
        return None

    def convert(self, a, b):
        if self.entry:
            self.enter()
        x = self.s[0]
        r = warm(x, a, b) if a in TEMP else x * WEIGHT[a] / WEIGHT[b] if a in WEIGHT else x * LENGTH[a] / LENGTH[b]
        self.save()
        self.s[0] = r

    # ---- display ---------------------------------------------------------------
    def show(self, x):
        mode, d = self.mode, self.places
        if mode == "fix" and x and not 1e-15 < abs(x) < 1e15:
            mode = "eng"
        if mode == "sci":
            return f"{x:.{d}E}"
        if mode == "eng":
            if x == 0:
                return f"{0:.{d}f} E+000"
            k = 3 * math.floor(math.log10(abs(x)) / 3 + 1e-12)
            m = x / 10.0 ** k
            if abs(round(m, d)) >= 1000:
                m, k = m / 1000, k + 3
            return f"{m:.{d}f} E{k:+04d}"
        if self.full:
            return f"{float(f'{x:.15g}'):,.15f}".rstrip("0").rstrip(".")
        while d < 15 and x != int(x) and float(f"{x:.{d}f}") == 0:           # always show at least one digit
            d += 1
        return f"{x:,.{d}f}"

    def others(self):
        x = self.s[0]
        if x != int(x) or abs(x) > 0xffffffff:
            return None
        n = int(x) & 0xffffffff
        return f"{n:X}", f"{n:o}", f"{n:b}"


def play(r, keys):
    """Run a line of words such as '3 enter 4 +'."""
    for w in keys.split():
        l = w.lower()
        if l in ("fix", "eng", "sci"):
            r.mode = l
        elif l in ("deg", "rad"):
            r.rad = l == "rad"
        elif l in BASES:
            if r.entry:
                r.enter()
            r.base = BASES[l]
        elif l in OPS or r.base == 10 and not w[0].isdigit() and not (w[0] in ".-" and w[1:]):
            r.do(l)
        else:
            if r.entry:
                r.enter()
            try:
                x = float(int(w, r.base)) if r.base != 10 else float(w)
            except ValueError:
                r.do(l)
                continue
            r.entry = w if r.base != 10 else repr(x)
    if r.entry:
        r.enter()


def compute(v, out):
    r = RPN()
    need(0 <= v.places <= 15, "Use from 0 to 15 decimal places.")
    r.places = v.places
    play(r, v.keys)
    for n, x in zip("XYZT", r.s):
        out.value(n, r.show(x), main=n == "X")
    out.value("Last x", r.show(r.last))
    out.value("Memory", r.show(r.mem))
    o = r.others()
    if o:
        for n, t in zip(("Hexadecimal", "Octal", "Binary"), o):
            out.value(n, t)


KEYS = [
    [("\u221ax", "sqrt"), ("x\u00b2", "x^2"), ("1/x", "1/x"), ("y\u02e3", "y^x"), ("x\u221ay", "y^(1/x)")],
    [("sin", "sin"), ("cos", "cos"), ("tan", "tan"), ("e\u02e3", "e^x"), ("ln", "ln")],
    [("asin", "asin"), ("acos", "acos"), ("atan", "atan"), ("10\u02e3", "10^x"), ("log", "log")],
    [("atan2", "atan2"), ("\u2192polar", ">polar"), ("\u2192rect", ">rect"), ("2\u02e3", "2^x"), ("log2", "log2")],
    [("\u00b0\u2192rad", ">rad"), ("rad\u2192\u00b0", ">deg"), ("\u03c0", "pi"), ("e", "e"), ("y log x", "ylogx")],
    [("RSS", "rss"), ("unRSS", "unrss"), ("x!", "x!"), ("GCD", "gcd"), ("LCM", "lcm")],
    [("frac", "frac"), ("int", "int"), ("split", "split"), ("floor", "floor"), ("ceil", "ceil")],
    [("round", "round"), ("y mod x", "mod"), ("x/y", "x/y"), ("swap x", "swapx"), ("swap", "swap")],
    [("and", "and"), ("or", "or"), ("xor", "xor"), ("not", "not"), ("x\u21c4M", "xm")],
    [("STO", "sto"), ("STO+", "sto+"), ("STO\u2212", "sto-"), ("STO\u00d7", "sto*"), ("STO\u00f7", "sto/")],
    [("RCL", "rcl"), ("RCL+", "rcl+"), ("RCL\u2212", "rcl-"), ("RCL\u00d7", "rcl*"), ("RCL\u00f7", "rcl/")],
    [("clear X", "clx"), ("clr stack", "clstack"), ("clr mem", "clmem"), ("clear all", "clall"), ("undo", "undo")]]
PAD = [[("roll \u2191", "up"), ("roll \u2193", "down"), ("x\u21c4y", "xy"), ("last x", "lastx")],
       [("7", None), ("8", None), ("9", None), ("\u00f7", "/")], [("4", None), ("5", None), ("6", None), ("\u00d7", "*")],
       [("1", None), ("2", None), ("3", None), ("\u2212", "-")], [("0", None), (".", None), ("\u00b1", "chs"), ("+", "+")]]


def panel(parent, app=None):
    """The calculator's own page: display on top, keys below."""
    import tkinter as tk
    from tkinter import ttk
    r = RPN()
    f = ttk.Frame(parent)
    mono = ("Consolas", 13)
    disp = tk.Frame(f, bg="#17212b", padx=12, pady=8, highlightthickness=2, highlightbackground="#17212b", highlightcolor="#3a7ca5")
    disp.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 2))
    disp.columnconfigure(1, weight=1)
    lab = {}
    for i, (n, op) in enumerate((("M", "xm"), ("L", "xl"), ("T", "xt"), ("Z", "xz"), ("Y", "xy"), ("X", None))):
        c = "#8fa3b3" if n in "ML" else "#e8eef3"
        tk.Label(disp, text=n, font=mono, bg="#17212b", fg="#6d8596").grid(row=i, column=0, sticky="w")
        lab[n] = tk.Label(disp, font=mono if n != "X" else ("Consolas", 20, "bold"), bg="#17212b", fg=c, anchor="e", cursor="hand2" if op else "")
        lab[n].grid(row=i, column=1, sticky="ew")
        if op:
            lab[n].bind("<Button-1>", lambda e, o=op: press(o))
    info = tk.Label(disp, font=("Consolas", 10), bg="#17212b", fg="#8fa3b3", anchor="w", justify="left")
    info.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(4, 0))
    msg = ttk.Label(f, foreground="#b23a31")
    msg.grid(row=1, column=0, columnspan=3, sticky="w")

    def refresh(text=""):
        for n, x in (("M", r.mem), ("L", r.last), ("T", r.s[3]), ("Z", r.s[2]), ("Y", r.s[1])):
            lab[n].config(text=r.show(x))
        lab["X"].config(text=(r.entry + "\u258f") if r.entry else r.show(r.s[0]), fg="#ffd479" if r.entry else "#ffffff")
        o = r.others()
        info.config(text=f"HEX {o[0]}    OCT {o[1]}\nBIN {o[2]}" if o else " \n ")
        msg.config(text=text)

    def press(op, digit=None):
        disp.focus_set()
        try:
            if digit is not None:
                r.key(digit)
            else:
                r.do(op)
            refresh()
        except CalcError as e:
            disp.bell()
            refresh(str(e))

    style = ttk.Style(f)
    style.configure("Rpn.TButton", padding=(2, 3), width=8)
    style.configure("RpnPad.TButton", padding=(2, 3), width=7, font=("Segoe UI", 12))
    left, right = ttk.Frame(f), ttk.Frame(f)
    left.grid(row=2, column=0, sticky="nw", padx=(0, 14), pady=(6, 0))
    right.grid(row=2, column=1, sticky="nw", pady=(6, 0))
    for i, row in enumerate(KEYS):
        for j, (t, op) in enumerate(row):
            ttk.Button(left, text=t, style="Rpn.TButton", takefocus=0, command=lambda o=op: press(o)).grid(row=i, column=j, padx=1, pady=1, sticky="ew")
    for i, row in enumerate(PAD):
        for j, (t, op) in enumerate(row):
            b = ttk.Button(right, text=t, style="RpnPad.TButton" if i else "Rpn.TButton", takefocus=0, command=(lambda o=op: press(o)) if op else (lambda d=t: press(None, d)))
            b.grid(row=i, column=j, padx=1, pady=1, sticky="ew")
    ttk.Button(right, text="Enter", style="RpnPad.TButton", takefocus=0, command=lambda: press("enter")).grid(row=5, column=0, columnspan=3, padx=1, pady=1, sticky="ew")
    ttk.Button(right, text="EXP", style="RpnPad.TButton", takefocus=0, command=lambda: press(None, "E")).grid(row=5, column=3, padx=1, pady=1, sticky="ew")

    opt = ttk.Frame(right)
    opt.grid(row=6, column=0, columnspan=4, sticky="ew", pady=(6, 0))
    def choices(row, title, names, start, cb):
        ttk.Label(opt, text=title).grid(row=row, column=0, sticky="w", pady=1)
        var = tk.StringVar(f, start)
        box = ttk.Frame(opt)
        box.grid(row=row, column=1, sticky="w")
        for n in names:
            ttk.Radiobutton(box, text=n, value=n, variable=var, takefocus=0, command=lambda: (cb(var.get()), refresh(), disp.focus_set())).pack(side="left", padx=(0, 6))
        return var
    def setbase(n):
        if r.entry:
            r.enter()
        r.base = BASES[n.lower()]
    choices(0, "Display", ("FIX", "ENG", "SCI"), "FIX", lambda n: setattr(r, "mode", n.lower()))
    ttk.Label(opt, text="Places").grid(row=1, column=0, sticky="w", pady=1)
    pl = ttk.Frame(opt)
    pl.grid(row=1, column=1, sticky="w")
    nvar, full = tk.StringVar(f, "2"), tk.BooleanVar(f, False)
    def places(n=None):
        if n is not None:
            nvar.set(str(max(0, min(15, n))))
        r.places, r.full = int(nvar.get()), full.get()
        refresh()
        disp.focus_set()
    ttk.Spinbox(pl, from_=0, to=15, width=4, textvariable=nvar, state="readonly", takefocus=0, command=places).pack(side="left")
    ttk.Checkbutton(pl, text="all that matter", variable=full, takefocus=0, command=places).pack(side="left", padx=8)
    choices(2, "Enter in", ("DEC", "HEX", "OCT", "BIN"), "DEC", setbase)
    choices(3, "Angles", ("DEG", "RAD"), "DEG", lambda n: setattr(r, "rad", n == "RAD"))
    for i, (t, names, a, b) in enumerate((("Temperature", TEMP, "\u00b0F", "\u00b0C"), ("Weight", list(WEIGHT), "lb", "kg"), ("Length", list(LENGTH), "in", "mm"))):
        ttk.Label(opt, text=t).grid(row=4 + i, column=0, sticky="w", pady=1, padx=(0, 8))
        box = ttk.Frame(opt)
        box.grid(row=4 + i, column=1, sticky="w")
        va, vb = tk.StringVar(f, a), tk.StringVar(f, b)
        ttk.Combobox(box, textvariable=va, values=names, width=4, state="readonly", takefocus=0).pack(side="left")
        def go(va=va, vb=vb):
            try:
                r.convert(va.get(), vb.get())
                refresh()
            except CalcError as e:
                refresh(str(e))
            disp.focus_set()
        ttk.Button(box, text="\u2192", width=3, takefocus=0, command=go).pack(side="left", padx=3)
        ttk.Combobox(box, textvariable=vb, values=names, width=4, state="readonly", takefocus=0).pack(side="left")

    def typed(e):
        k, c = e.keysym, e.char
        if e.state & 4:                                                    # leave Ctrl shortcuts alone
            return None
        acts = {"Return": "enter", "KP_Enter": "enter", "Up": "up", "Down": "down", "End": "xy"}
        if k in acts:
            press(acts[k])
        elif k == "BackSpace":
            r.entry = r.entry[:-1]
            refresh()
        elif k == "Delete":
            r.entry = ""
            refresh()
        elif k in ("Left", "Right", "Home"):
            full.set(False)
            places(2 if k == "Home" else r.places + (1 if k == "Right" else -1))
        elif c and r.key(c):
            refresh()
        elif c and c in "+-*/":
            press(c)
        elif c in ("'", "="):
            press("chs")
        elif c and c.upper() in "LISUXP":
            press({"L": "lastx", "I": "1/x", "S": "clstack", "U": "undo", "X": "clx", "P": "pi"}[c.upper()])
        elif c and c.upper() == "Z":
            full.set(not full.get())
            places()
        else:
            return None
        return "break"
    disp.config(takefocus=1)
    disp.bind("<Key>", typed)
    disp.bind("<Button-1>", lambda e: disp.focus_set())
    f.focus_calc = disp.focus_set
    refresh()
    return f


calc = Calculator(
    "RPN scientific calculator",
    "Reverse Polish calculator with a four-level stack, like a Hewlett-Packard.",
    [Text("keys", "Keys to press", "3 enter 4 + 5 *"), Int("places", "Decimal places", 2)],
    compute, panel=panel)


if __name__ == "__main__":
    calc.main()
