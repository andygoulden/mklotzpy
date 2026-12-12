"""How a calculator is described: input fields, a compute function and a drawing function."""
import inspect
import pathlib

from .util import CalcError, Cancelled, fx, fg, num, data_section


class Field:
    kind = "text"

    def __init__(self, name, label, default="", unit="", show=None, help="", optional=False):
        self.label_fn = label if callable(label) else None       # label that depends on earlier inputs
        self.name, self.label, self.default, self.unit = name, name if self.label_fn else label, default, unit
        self.show, self.help, self.optional = show, help, optional

    def visible(self, v):
        return True if self.show is None else bool(self.show(v))

    def default_for(self, v):
        return self.default(v) if callable(self.default) else self.default

    def parse(self, s):
        return s

    def text(self, value):
        return "" if value is None else str(value)


class Num(Field):
    """Floating point input. `default` may be a function of the earlier inputs."""
    kind = "num"

    def __init__(self, name, label, default=None, unit="", show=None, help="", optional=False, places=None):
        super().__init__(name, label, default, unit, show, help, optional)
        self.places = places

    def parse(self, s):
        if s is None or (isinstance(s, str) and not s.strip()):
            if self.optional:
                return None
            raise CalcError(f"Enter a value for “{self.label}”.")
        try:
            return num(s)
        except ValueError:
            raise CalcError(f"“{self.label}” needs a number (got “{s}”).") from None

    def text(self, value):
        if value is None:
            return ""
        return fx(value, self.places) if self.places is not None else fg(value, 8)


class Int(Num):
    kind = "int"

    def parse(self, s):
        x = super().parse(s)
        if x is None:
            return None
        if abs(x - round(x)) > 1e-9:
            raise CalcError(f"“{self.label}” needs a whole number.")
        return int(round(x))

    def text(self, value):
        return "" if value is None else str(int(value))


class Choice(Field):
    """One of a list of options; each option is 'Label' or ('key', 'Label')."""
    kind = "choice"

    def __init__(self, name, label, options, default=None, show=None, help=""):
        self.source = options if callable(options) else None      # options that depend on a Data field
        self.options = [] if self.source else self._tidy(options)
        super().__init__(name, label, default, "", show, help)

    @staticmethod
    def _tidy(options):
        return [(o, o) if isinstance(o, str) else (str(o[0]), o[1]) for o in options]

    def refresh(self, v):
        if self.source:
            self.options = self._tidy(self.source(v)) or [("", "(none)")]

    def default_for(self, v):
        d = super().default_for(v)
        return d if d is not None and any(k == d for k, _ in self.options) else self.options[0][0]

    def parse(self, s):
        s = str(s)
        for k, l in self.options:
            if s == str(k) or s == l:
                return k
        low = s.lower().strip()
        hits = [k for k, l in self.options if str(k).lower().startswith(low) or l.lower().startswith(low)]
        if low and len(hits) >= 1:
            return hits[0]
        raise CalcError(f"“{self.label}” must be one of: " + ", ".join(l for _, l in self.options))

    def text(self, value):
        return next((l for k, l in self.options if k == value), str(value))


class Text(Field):
    """One line of free text."""


class Data(Field):
    """A block of data, pre-loaded from the .DAT file that sits beside the calculator."""
    kind = "data"

    def __init__(self, name, label, file=None, show=None, help="", height=10, text=None):
        super().__init__(name, label, None, "", show, help)
        self.file, self.height, self.folder = file, height, None
        self._cache = text

    def default_for(self, v):
        if self._cache is None:
            path = pathlib.Path(self.folder or ".") / self.file
            self._cache = data_section(path.read_text(encoding="utf-8", errors="replace")) if path.exists() else ""
        return self._cache


class Values:
    """Attribute access to the inputs; tick() lets long searches be stopped."""

    def __init__(self, cancel=None):
        self._cancel = cancel

    def get(self, name, default=None):
        return getattr(self, name, default)

    def __getitem__(self, name):
        return getattr(self, name)

    def tick(self):
        if self._cancel and self._cancel():
            raise Cancelled()


class Result:
    """Ordered output of a calculation. Extra attributes can carry geometry to the drawing."""

    def __init__(self):
        self.items = []

    def value(self, label, val, unit="", places=4, main=False):
        self.items.append(("value", label, val, unit, places, main))

    def main(self, label, val, unit="", places=4):
        self.value(label, val, unit, places, True)

    def heading(self, text):
        self.items.append(("heading", text))

    def text(self, text):
        self.items.append(("text", text))

    def warn(self, text):
        self.items.append(("warn", text))

    def table(self, cols, rows, places=4, title=None):
        """places: one number for every column, or a list with one entry per column."""
        rows = [list(r) for r in rows]
        if not isinstance(places, (list, tuple)):
            places = [places] * len(cols)
        self.items.append(("table", list(cols), rows, list(places), title))

    # ---- text output -------------------------------------------------------
    @staticmethod
    def cells(item):
        _, cols, rows, places, _t = item
        return [[fx(c, p) if not isinstance(c, str) else c for c, p in zip(r, places)] for r in rows]

    @classmethod
    def table_lines(cls, item):
        """A table as lines of fixed-width text: headings, rule, then the rows."""
        cells = cls.cells(item)
        w = [max([len(str(c))] + [len(r[i]) for r in cells]) for i, c in enumerate(item[1])]
        left = [any(isinstance(r[i], str) for r in item[2]) for i in range(len(item[1]))]
        just = lambda s, i: s.ljust(w[i]) if left[i] else s.rjust(w[i])
        return (["  ".join(just(str(c), i) for i, c in enumerate(item[1])).rstrip(), "  ".join("-" * x for x in w)]
                + ["  ".join(just(c, i) for i, c in enumerate(r)).rstrip() for r in cells])

    def as_text(self):
        out = []
        width = max([len(i[1]) for i in self.items if i[0] == "value"] + [0])
        for it in self.items:
            k = it[0]
            if k == "value":
                out.append(f"{it[1]:<{width}} = {fx(it[2], it[4])}{' ' + it[3] if it[3] else ''}")
            elif k == "heading":
                out += ["", it[1], "-" * len(it[1])]
            elif k == "text":
                out.append(it[1])
            elif k == "warn":
                out.append("WARNING: " + it[1])
            elif k == "table":
                out += [""] + ([it[4]] if it[4] else []) + self.table_lines(it)
        return "\n".join(out).strip("\n") + "\n"

    def numbers(self):
        """Every numeric output (used by the tests)."""
        out = []
        for it in self.items:
            if it[0] == "value" and isinstance(it[2], (int, float)):
                out.append(it[2])
            elif it[0] == "table":
                out += [c for r in it[2] for c in r if isinstance(c, (int, float))]
        return out


class Calculator:
    def __init__(self, title, summary, fields, compute, draw=None, slow=False, panel=None, live=True):
        self.title, self.summary, self.fields = title, summary, fields
        self._compute, self._draw = compute, draw
        self.slow, self.panel = slow, panel
        mod = inspect.getmodule(compute)
        self.path = pathlib.Path(compute.__code__.co_filename).resolve()
        self.folder, self.name = self.path.parent, self.path.stem
        self.group = self.folder.parent.name
        self.doc = inspect.cleandoc(mod.__doc__ or "") if mod and mod.__doc__ else ""
        for f in fields:
            if f.kind == "data":
                f.folder = self.folder

    def resolve(self, given=None, cancel=None):
        """Turn raw inputs (text or numbers) into Values, filling in defaults in order."""
        given = given or {}
        unknown = set(given) - {f.name for f in self.fields}
        if unknown:
            raise CalcError("Unknown input: " + ", ".join(sorted(unknown)))
        v = Values(cancel)
        for f in sorted(self.fields, key=lambda f: f.kind != "data"):     # data first: choices may need it
            if f.kind == "choice":
                f.refresh(v)
            if f.label_fn:
                f.label = f.label_fn(v)
            if f.name in given:
                try:
                    val = f.parse(given[f.name])
                except CalcError:
                    if f.visible(v):
                        raise
                    val = f.default_for(v)
            else:
                val = f.default_for(v)
            setattr(v, f.name, val)
        return v

    def compute(self, v):
        out = Result()
        try:
            self._compute(v, out)
        except (CalcError, Cancelled):
            raise
        except (ZeroDivisionError, ValueError, OverflowError) as e:
            raise CalcError("These inputs don't describe a solvable problem "
                            f"({str(e) or type(e).__name__}).") from e
        return out

    def drawings(self, v, out):
        """List of Drawing/Chart objects (possibly empty)."""
        if not self._draw:
            return []
        d = self._draw(v, out)
        return [] if d is None else (list(d) if isinstance(d, (list, tuple)) else [d])

    def run(self, **given):
        """Library use:  calc.run(d=1.0).as_text()"""
        return self.compute(self.resolve(given))

    def main(self, argv=None):
        from .launch import main
        main(self, argv)
