"""The window: a tab for each group, a list of calculators on the left, and the chosen
calculator's inputs, diagram and results on the right."""
import math
import os
import pathlib
import queue
import threading
import tkinter as tk
import traceback
from tkinter import filedialog, font as tkfont, messagebox, ttk

from . import capture, discover, markdown
from .drawing import INK, SOFT
from .spec import Result
from .util import CalcError, Cancelled, fx

APP = "Marv Klotz's Workshop Calculators"
LINE, RED, BLUE, PALE = "#d5dbe1", "#b42318", "#1b64be", "#f5f7f9"
MOST_ROWS = 3000                                                     # longest table shown in the window

ABOUT = """These 133 calculators are Python versions of the DOS programs that Marvin W. Klotz wrote for home machinists and gave away for many years.

The programs, and the notes shown under Help, are Marv's work. Their collection was preserved by Andy Goulden at github.com/andygoulden/mklotzpy, with Marv's permission to convert and share it.

A few calculations differ from the originals where those had mistakes. The README file lists them.

Check any result that matters before you cut metal."""


# ---- start-up ------------------------------------------------------------------
def make_root(title):
    if os.name == "nt":
        import ctypes
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)            # sharp text on scaled displays
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("mklotz.calculators")
        except (AttributeError, OSError):
            pass
    root = tk.Tk()
    root.title(title)
    root.k = root.winfo_fpixels("1i") / 96
    root.tk.call("tk", "scaling", root.winfo_fpixels("1i") / 72)
    icon = pathlib.Path(__file__).with_name("icon.png")
    if icon.exists():
        root.icon = tk.PhotoImage(master=root, file=str(icon))
        root.iconphoto(True, root.icon)
    ui = "Segoe UI" if "Segoe UI" in tkfont.families(root) else tkfont.nametofont("TkDefaultFont").actual("family")
    mono = "Consolas" if "Consolas" in tkfont.families(root) else "TkFixedFont"
    root.ui, root.mono = ui, mono
    for n in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
        tkfont.nametofont(n).configure(family=ui, size=10, weight="normal")
    s, k = ttk.Style(root), root.k
    s.configure(".", font=(ui, 10))
    s.configure("TNotebook.Tab", padding=(round(16 * k), round(6 * k)), font=(ui, 11))
    s.configure("Treeview", rowheight=round(25 * k), borderwidth=0)
    s.configure("Title.TLabel", font=(ui, 17, "bold"), foreground=INK)
    s.configure("Soft.TLabel", foreground=SOFT)
    s.configure("Small.TLabel", foreground=SOFT, font=(ui, 9))
    s.configure("Link.TLabel", foreground=BLUE)
    s.configure("White.TFrame", background="#ffffff")
    root.report_callback_exception = lambda t, e, tb: (traceback.print_exception(t, e, tb),
                                                       messagebox.showerror(APP, f"Something went wrong:\n\n{t.__name__}: {e}", parent=root))
    return root


def place_window(root, w, h):
    k, sw, sh = root.k, root.winfo_screenwidth(), root.winfo_screenheight()
    w, h = min(round(w * k), sw - 40), min(round(h * k), sh - 100)
    root.geometry(f"{w}x{h}+{max(0, (sw - w) // 2)}+{max(0, (sh - h) // 3)}")
    root.minsize(min(round(820 * k), sw), min(round(520 * k), sh))


# ---- pieces ----------------------------------------------------------------------
class Scrolled(ttk.Frame):
    """A frame whose contents scroll up and down when they don't fit."""

    def __init__(self, parent):
        super().__init__(parent)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        bg = ttk.Style(self).lookup("TFrame", "background") or "#f0f0f0"
        self.canvas = tk.Canvas(self, highlightthickness=0, bd=0, background=bg, width=10, height=10)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.bar = ttk.Scrollbar(self, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self._set)
        self.body = ttk.Frame(self.canvas)
        self.win = self.canvas.create_window(0, 0, window=self.body, anchor="nw")
        self.body.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=(0, 0, e.width, e.height)))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self.win, width=e.width))

    def _set(self, a, b):
        if float(a) <= 0 and float(b) >= 1:
            self.bar.grid_remove()
            self.canvas.yview_moveto(0)
        else:
            self.bar.grid(row=0, column=1, sticky="ns")
        self.bar.set(a, b)

    def wheel(self, widget):
        """Scroll when the wheel is turned over widget or anything in it (except text boxes)."""
        if not isinstance(widget, tk.Text):
            widget.bind("<MouseWheel>", self._wheel)
            for w in widget.winfo_children():
                self.wheel(w)

    def _wheel(self, e):
        if self.bar.winfo_ismapped():
            self.canvas.yview_scroll(-1 if e.delta > 0 else 1, "units")
        return "break"


def text_box(parent, root, **kw):
    """A Text with scrollbars, in a frame. Returns (frame, text)."""
    f = ttk.Frame(parent)
    f.columnconfigure(0, weight=1)
    f.rowconfigure(0, weight=1)
    wrap = kw.pop("wrap", "none")
    t = tk.Text(f, wrap=wrap, relief="flat", bd=0, highlightthickness=1, highlightbackground=LINE, highlightcolor="#7aa7dd", background="#ffffff",
                foreground=INK, insertbackground=INK, **kw)
    t.grid(row=0, column=0, sticky="nsew")
    v = ttk.Scrollbar(f, command=t.yview)
    h = ttk.Scrollbar(f, orient="horizontal", command=t.xview)

    def auto(bar, **pos):
        def put(a, b):
            if float(a) <= 0 and float(b) >= 1:
                bar.grid_remove()
            else:
                bar.grid(**pos)
            bar.set(a, b)
        return put
    t.configure(yscrollcommand=auto(v, row=0, column=1, sticky="ns"), xscrollcommand=auto(h, row=1, column=0, sticky="ew") if wrap == "none" else None)
    return f, t


class Picture(tk.Canvas):
    """Paints one Drawing or Chart; charts show values under the mouse."""

    def __init__(self, parent, root):
        super().__init__(parent, background="#ffffff", highlightthickness=0, bd=0, width=80, height=60)
        self.root, self.item = root, None
        self.bind("<Configure>", lambda e: self.paint())
        self.bind("<Motion>", self.hover)
        self.bind("<Leave>", lambda e: self.delete("hover"))

    def show(self, item):
        self.item = item
        self.paint()

    def paint(self):
        self.delete("all")
        w, h, k = self.winfo_width(), self.winfo_height(), self.root.k
        if not self.item or w < 60 or h < 60:
            return
        ui = self.root.ui
        for p in self.item.render(w, h, k):
            if p[0] == "line":
                _, pts, c, wd, dash, arrow = p
                if len(pts) > 1:
                    self.create_line(*[x for q in pts for x in q], fill=c, width=wd, dash=self.dashes(dash), arrow=arrow or "none", arrowshape=(8 * k, 9 * k, 3 * k))
            elif p[0] == "poly":
                _, pts, fill, c, wd, dash = p
                if len(pts) > 1:
                    self.create_polygon(*[x for q in pts for x in q], fill=fill or "", outline=c or "", width=wd if c else 0, dash=self.dashes(dash))
            elif p[0] == "oval":
                _, x0, y0, x1, y1, fill, c, wd, dash = p
                self.create_oval(x0, y0, x1, y1, fill=fill or "", outline=c or "", width=wd if c else 0, dash=self.dashes(dash))
            else:
                _, x, y, s, c, size, anc, bold, bg = p
                t = self.create_text(x, y, text=s, fill=c, font=(ui, -max(1, round(size)), "bold" if bold else "normal"), anchor="center" if anc == "c" else anc)
                if bg:
                    l, u, r, b = self.bbox(t)
                    self.tag_lower(self.create_rectangle(l - 1, u, r + 1, b, fill=bg, outline=""), t)

    @staticmethod
    def dashes(d):
        return tuple(max(1, round(x)) for x in d) if d else ()

    def hover(self, e):
        self.delete("hover")
        hit = self.item.probe(e.x, e.y) if hasattr(self.item, "probe") else None
        if not hit:
            return
        x, text, dots = hit
        l, t, r, b = self.item.box[:4]
        k = self.root.k
        self.create_line(x, t, x, b, fill="#9aa7b3", tags="hover")
        for px, py, c in dots:
            self.create_oval(px - 4 * k, py - 4 * k, px + 4 * k, py + 4 * k, fill=c, outline="#ffffff", width=1.5 * k, tags="hover")
        right = x < (l + r) / 2
        i = self.create_text(x + (12 if right else -12) * k, t + 10 * k, text=text, anchor="nw" if right else "ne", font=(self.root.ui, -round(12 * k)), fill=INK, tags="hover")
        a = self.bbox(i)
        self.tag_lower(self.create_rectangle(a[0] - 6 * k, a[1] - 4 * k, a[2] + 6 * k, a[3] + 4 * k, fill="#ffffff", outline="#b8c1ca", tags="hover"), i)


class Gallery(tk.Frame):
    """One to four pictures arranged to suit the space."""

    def __init__(self, parent, root):
        super().__init__(parent, background=LINE, bd=0, highlightthickness=1, highlightbackground=LINE)
        self.pics, self.root, self.n, self.shape = [], root, 0, None
        self.bind("<Configure>", lambda e: self.arrange())

    def show(self, items):
        while len(self.pics) < len(items):
            self.pics.append(Picture(self, self.root))
        if len(items) != self.n:
            self.n, self.shape = len(items), None
        for p, d in zip(self.pics, items):
            p.item = d
        self.arrange()
        for p, d in zip(self.pics, items):
            p.show(d)

    def arrange(self):
        w, h = self.winfo_width(), self.winfo_height()
        if not self.n or w < 20:
            return
        cols = min([c for c in range(1, self.n + 1) if self.n % c == 0], key=lambda c: abs(math.log((w / c) / (h / math.ceil(self.n / c)) / 1.35)))
        rows = math.ceil(self.n / cols)
        if (cols, rows) == self.shape:
            return
        self.shape = (cols, rows)
        for i in range(8):
            self.columnconfigure(i, weight=1 if i < cols else 0, uniform="c" if i < cols else "")
            self.rowconfigure(i, weight=1 if i < rows else 0, uniform="r" if i < rows else "")
        for i, p in enumerate(self.pics):
            if i < self.n:
                span = cols - i % cols if i == self.n - 1 else 1
                p.grid(row=i // cols, column=i % cols, columnspan=span, sticky="nsew", padx=(0, 1 if i % cols + span < cols else 0), pady=(0, 1 if i // cols < rows - 1 else 0))
            else:
                p.grid_forget()


# ---- one calculator ----------------------------------------------------------------
class CalcPage(ttk.Frame):
    def __init__(self, parent, calc, root):
        k = root.k
        super().__init__(parent, padding=(round(16 * k), round(10 * k), round(14 * k), round(12 * k)))
        self.calc, self.root, self.k = calc, root, k
        self.given, self.rows, self.setting = {}, {}, False
        self.job, self.run_id, self.cancel, self.out, self.queue = None, 0, None, None, queue.Queue()
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        top = ttk.Frame(self)
        top.grid(row=0, column=0, sticky="ew", pady=(0, round(10 * k)))
        top.columnconfigure(0, weight=1)
        head = ttk.Frame(top)
        head.grid(row=0, column=0, sticky="w")
        ttk.Label(head, text=calc.title, style="Title.TLabel").pack(side="left")
        ttk.Label(head, text=calc.name.upper(), style="Small.TLabel").pack(side="left", padx=round(10 * k), pady=(round(8 * k), 0))
        ttk.Label(top, text=calc.summary, style="Soft.TLabel").grid(row=1, column=0, sticky="w")
        self.help_button = ttk.Button(top, text="Help", command=self.toggle_help)
        self.help_button.grid(row=0, column=1, rowspan=2, sticky="e")
        self.help = None
        if calc.panel:
            self.body = calc.panel(self, self)
        else:
            self.body = self.build()
        self.body.grid(row=1, column=0, sticky="nsew")
        if not calc.panel:
            self.refresh()

    # ---- layout
    def build(self):
        k = self.k
        pane = ttk.PanedWindow(self, orient="horizontal")
        left = ttk.Frame(pane)
        left.columnconfigure(0, weight=1)
        left.rowconfigure(0, weight=1)
        self.form = Scrolled(left)
        self.form.grid(row=0, column=0, sticky="nsew")
        self.fill_form(self.form.body)
        bar = ttk.Frame(left)
        bar.grid(row=1, column=0, sticky="ew", pady=(round(8 * k), 0))
        ttk.Button(bar, text="Reset inputs", command=self.reset).pack(side="left")
        right = ttk.Frame(pane)
        right.columnconfigure(0, weight=1)
        right.rowconfigure(0, weight=1)
        self.split = ttk.PanedWindow(right, orient="vertical")
        self.split.grid(row=0, column=0, sticky="nsew")
        self.gallery = Gallery(self.split, self.root)
        res = ttk.Frame(self.split)
        res.columnconfigure(0, weight=1)
        res.rowconfigure(1, weight=1)
        self.status = ttk.Frame(res)
        self.status_text = ttk.Label(self.status, style="Soft.TLabel", text="Working…")
        self.status_text.pack(side="left")
        ttk.Button(self.status, text="Stop", command=self.stop).pack(side="left", padx=8)
        box, t = text_box(res, self.root, font=(self.root.ui, 10), padx=round(12 * k), pady=round(8 * k), height=6, width=20, cursor="arrow")
        box.grid(row=1, column=0, sticky="nsew")
        t.tag_configure("label", foreground=SOFT)
        t.tag_configure("main", font=(self.root.ui, 11, "bold"))
        t.tag_configure("head", font=(self.root.ui, 10, "bold"), spacing1=round(10 * k), spacing3=round(3 * k))
        t.tag_configure("warn", foreground=RED)
        t.tag_configure("table", font=(self.root.mono, 10))
        t.tag_configure("cols", font=(self.root.mono, 10), foreground=SOFT)
        t.tag_configure("row", spacing1=round(2 * k), spacing3=round(2 * k))
        t.tag_configure("plain", spacing1=round(2 * k), wrap="word")
        t.configure(state="disabled")
        t.bind("<Button-1>", lambda e: t.focus_set())
        self.text = t
        acts = ttk.Frame(res)
        acts.grid(row=2, column=0, sticky="ew", pady=(round(8 * k), 0))
        for n, c in (("Copy results", self.copy), ("Save results…", self.save), ("Add to PHOTO file", self.photo)):
            ttk.Button(acts, text=n, command=c).pack(side="left", padx=(0, 6))
        self.note = ttk.Label(acts, style="Soft.TLabel")
        self.note.pack(side="left", padx=6)
        self.split.add(res, weight=2)
        self.res = res
        big = any(f.kind == "data" for f in self.calc.fields)
        pane.add(left, weight=0)
        pane.add(right, weight=1)
        left.configure(width=round((400 if big else 350) * k), height=100)
        left.grid_propagate(False)
        return pane

    def fill_form(self, body):
        k, r = self.k, 0
        body.columnconfigure(0, weight=1)
        for f in self.calc.fields:
            lab = ttk.Label(body, text=f.label, wraplength=round(190 * k), justify="left")
            row = {"label": lab, "field": f, "r": r, "shown": None, "var": None, "error": False}
            hint = ttk.Label(body, text=f.help, style="Small.TLabel", wraplength=round(300 * k), justify="left") if f.help else None
            if f.kind == "data":
                box = ttk.Frame(body)
                box.columnconfigure(0, weight=1)
                fr, t = text_box(box, self.root, font=(self.root.mono, 10), width=30, height=max(14, f.height), padx=6, pady=4, undo=True)
                fr.grid(row=0, column=0, sticky="ew")
                t.bind("<<Modified>>", lambda e, w=row: self.data_edited(w))
                t.bind("<Tab>", lambda e: (e.widget.tk_focusNext().focus_set(), "break")[1])
                b = ttk.Frame(box)
                b.grid(row=1, column=0, sticky="w", pady=(4, 0))
                for n, c in (("Open…", self.open_data), ("Save as…", self.save_data), ("Reset", self.reset_data)):
                    ttk.Button(b, text=n, width=9, command=lambda c=c, w=row: c(w)).pack(side="left", padx=(0, 4))
                row.update(widget=box, text=t)
                lab.configure(wraplength=round(340 * k))
                lab.grid(row=r, column=0, columnspan=3, sticky="w", pady=(6, 2))
                box.grid(row=r + 1, column=0, columnspan=3, sticky="ew", padx=(0, 4))
                r += 1
                cells = [lab, box]
            else:
                var = tk.StringVar(self)
                row["var"] = var
                long = f.kind == "choice" and max([len(l) for _, l in f.options] + [0]) > 16 or f.kind == "text"
                if f.kind == "choice":
                    w = ttk.Combobox(body, textvariable=var, state="readonly", width=12, values=[l for _, l in f.options])
                    w.bind("<<ComboboxSelected>>", lambda e, w=w: w.selection_clear())
                    w.bind("<MouseWheel>", lambda e: self.form._wheel(e))
                else:
                    w = ttk.Entry(body, textvariable=var, width=14)
                    w.bind("<FocusIn>", lambda e, w=w: w.after_idle(w.select_range, 0, "end"))
                    w.bind("<FocusOut>", lambda e, x=row: self.left_field(x))
                    w.bind("<Return>", lambda e: self.refresh())
                var.trace_add("write", lambda *a, x=row: self.edited(x))
                row["widget"] = w
                unit = ttk.Label(body, text=f.unit, style="Soft.TLabel") if f.unit else None
                if long:
                    lab.configure(wraplength=round(340 * k))
                    lab.grid(row=r, column=0, columnspan=3, sticky="w", pady=(6, 2))
                    w.grid(row=r + 1, column=0, columnspan=2 if unit else 3, sticky="ew", pady=(0, 3), padx=(0, 4))
                    r += 1
                else:
                    lab.grid(row=r, column=0, sticky="w", pady=3, padx=(0, 8))
                    w.grid(row=r, column=1, columnspan=1 if unit else 2, sticky="ew", pady=3, padx=(0, 4))
                if unit:
                    unit.grid(row=r, column=2, sticky="w", padx=(2, 4))
                cells = [lab, w] + ([unit] if unit else [])
            r += 1
            if hint:
                hint.grid(row=r, column=0, columnspan=3, sticky="w", pady=(0, 4))
                cells.append(hint)
                r += 1
            row["cells"] = cells
            self.rows[f.name] = row
        self.form.wheel(body)

    # ---- inputs
    def edited(self, row):
        if self.setting:
            return
        f = row["field"]
        self.given[f.name] = row["var"].get()
        self.later()

    def left_field(self, row):
        """An input left blank goes back to its normal starting value."""
        f = row["field"]
        if not row["var"].get().strip() and f.kind in ("num", "int") and not f.optional and f.name in self.given:
            del self.given[f.name]
            self.refresh()

    def data_edited(self, row):
        t = row["text"]
        if t.edit_modified():
            t.edit_modified(False)
            if not self.setting:
                self.given[row["field"].name] = t.get("1.0", "end-1c")
                self.later()

    def set_data(self, row, text):
        self.setting = True
        row["text"].delete("1.0", "end")
        row["text"].insert("1.0", text)
        row["text"].edit_modified(False)
        row["text"].edit_reset()
        self.setting = False

    def open_data(self, row):
        p = filedialog.askopenfilename(parent=self, title="Open data", filetypes=[("Data files", "*.dat *.txt *.csv *.36 *.81"), ("All files", "*.*")])
        if p:
            raw = pathlib.Path(p).read_bytes()
            try:
                t = raw.decode("utf-8-sig")
            except UnicodeDecodeError:
                t = raw.decode("cp437")
            self.set_data(row, t.replace("\r\n", "\n").replace("\x1a", ""))
            self.given[row["field"].name] = row["text"].get("1.0", "end-1c")
            self.refresh()

    def save_data(self, row):
        self.write_file(row["text"].get("1.0", "end-1c") + "\n", (row["field"].file or self.calc.name + ".dat"), "Save data")

    def reset_data(self, row):
        self.given.pop(row["field"].name, None)
        row["shown_default"] = None
        self.refresh()

    def reset(self):
        self.given.clear()
        for r in self.rows.values():
            r["shown_default"] = None
        self.refresh()

    # ---- calculating
    def later(self):
        if self.job:
            self.after_cancel(self.job)
        self.job = self.after(250, self.refresh)

    def refresh(self):
        if self.job:
            self.after_cancel(self.job)
            self.job = None
        if self.cancel:
            self.cancel.set()
        self.run_id += 1
        self.cancel = stop = threading.Event()
        try:
            v = self.calc.resolve(self.given, stop.is_set)
        except CalcError as e:
            self.finish(None, [], str(e))
            return
        self.sync(v)
        me = self.run_id

        def work():
            try:
                out = self.calc.compute(v)
                try:
                    pics = self.calc.drawings(v, out)
                except Exception:                                       # a missing picture must not hide the answer
                    traceback.print_exc()
                    pics = []
                self.queue.put((me, out, pics, None))
            except Cancelled:
                pass
            except CalcError as e:
                self.queue.put((me, None, [], str(e)))
            except Exception as e:
                traceback.print_exc()
                self.queue.put((me, None, [], f"These inputs could not be worked out ({type(e).__name__}: {e})."))
        threading.Thread(target=work, daemon=True).start()
        self.poll(me, 0)

    def poll(self, me, waited):
        if me != self.run_id or not self.winfo_exists():
            return
        try:
            while True:
                who, out, pics, err = self.queue.get_nowait()
                if who == me:
                    self.finish(out, pics, err)
                    return
        except queue.Empty:
            pass
        if waited > 400 and not self.status.winfo_ismapped():
            self.status.grid(row=0, column=0, sticky="w", pady=(0, 6))
        step = 10 if waited < 200 else 50
        self.after(step, self.poll, me, waited + step)

    def stop(self):
        self.cancel.set()
        self.run_id += 1
        self.finish(None, [], "Stopped. Change an input to try again.")

    def sync(self, v):
        """Bring the form up to date: starting values, labels, lists, and which inputs apply."""
        self.setting = True
        for name, row in self.rows.items():
            f = row["field"]
            on = f.visible(v)
            if on != row["shown"]:
                row["shown"] = on
                for c in row["cells"]:
                    c.grid() if on else c.grid_remove()
            row["label"].configure(text=f.label)
            val = getattr(v, name)
            if f.kind == "data":
                if name not in self.given and row.get("shown_default") != val:
                    row["shown_default"] = val
                    self.set_data(row, val)
                    self.setting = True
                continue
            if f.kind == "choice":
                opts = [l for _, l in f.options]
                if list(row["widget"]["values"]) != opts:
                    row["widget"]["values"] = opts
            if name not in self.given or f.kind == "choice":
                s = f.text(val)
                if row["var"].get() != s:
                    row["var"].set(s)
        self.setting = False

    def finish(self, out, pics, err):
        self.status.grid_remove()
        self.note.configure(text="")
        self.out = out
        panes = [str(p) for p in self.split.panes()]
        if pics:
            if str(self.gallery) not in panes:
                self.split.insert(0, self.gallery, weight=3)
            self.gallery.show(pics)
        elif str(self.gallery) in panes and not err:
            self.split.forget(self.gallery)
        elif err:
            self.gallery.show([])
            for p in self.gallery.pics:
                p.show(None)
        t = self.text
        at = t.yview()[0]
        t.configure(state="normal")
        t.delete("1.0", "end")
        if err:
            t.insert("end", err, ("warn", "plain"))
        else:
            self.write(t, out)
        t.configure(state="disabled")
        t.yview_moveto(at)

    def write(self, t, out):
        font = tkfont.Font(font=(self.root.ui, 10))
        wide = max([font.measure(i[1]) for i in out.items if i[0] == "value"] + [0]) + round(22 * self.k)
        t.configure(tabs=(wide,))
        t.tag_configure("row", lmargin2=wide)
        for it in out.items:
            kind = it[0]
            if t.index("end-1c") != "1.0":
                t.insert("end", "\n")
            if kind == "value":
                t.insert("end", it[1] + "\t", ("label", "row"))
                t.insert("end", fx(it[2], it[4]) + (" " + it[3] if it[3] else ""), ("main" if it[5] else "", "row"))
            elif kind == "heading":
                t.insert("end", it[1], "head")
            elif kind == "warn":
                t.insert("end", it[1], ("warn", "plain"))
            elif kind == "text":
                t.insert("end", it[1], "table" if "   " in it[1].strip() else "plain")
            else:
                if it[4]:
                    t.insert("end", it[4] + "\n", "head")
                elif t.index("end-1c") != "1.0":
                    t.insert("end", "\n", "plain")
                more = len(it[2]) - MOST_ROWS
                ls = Result.table_lines(it if more <= 0 else (*it[:2], it[2][:MOST_ROWS], *it[3:]))
                t.insert("end", "\n".join(ls[:2]) + "\n", "cols")
                t.insert("end", "\n".join(ls[2:]), "table")
                if more > 0:
                    t.insert("end", f"\n… and {more:,} more lines. Copy or save the results to see them all.", "plain")

    # ---- results
    def result_text(self):
        if not self.out:
            return None
        v = self.calc.resolve(self.given)
        ins = [(f.label, f.text(getattr(v, f.name)) + (" " + f.unit if f.unit else "")) for f in self.calc.fields if f.visible(v) and f.kind != "data"]
        w = max([len(a) for a, _ in ins] + [0])
        return self.calc.title.upper() + "\n\n" + "".join(f"{a:<{w}} : {b}\n" for a, b in ins) + ("\n" if ins else "") + self.out.as_text()

    def act(self, fn):
        t = self.result_text()
        if not t:
            self.note.configure(text="There are no results yet.")
            return
        try:
            msg = fn(t)
        except OSError as e:
            messagebox.showerror(APP, f"That could not be saved.\n\n{e}", parent=self)
            return
        if msg:
            self.note.configure(text=msg)
            self.after(4000, lambda: self.note.winfo_exists() and self.note.configure(text=""))

    def copy(self):
        def go(t):
            self.clipboard_clear()
            self.clipboard_append(t)
            return "Copied."
        self.act(go)

    def write_file(self, text, name, title):
        p = filedialog.asksaveasfilename(parent=self, title=title, initialfile=name, defaultextension=pathlib.Path(name).suffix or ".txt", filetypes=[("All files", "*.*")])
        if p:
            pathlib.Path(p).write_text(text, encoding="utf-8")
            return f"Saved {pathlib.Path(p).name}."
        return None

    def save(self):
        self.act(lambda t: self.write_file(t, self.calc.name + ".txt", "Save results"))

    def photo(self):
        self.act(lambda t: f"Added to {capture.append(t).name}.")

    # ---- help
    def toggle_help(self):
        if self.help and self.help.winfo_ismapped():
            self.help.grid_remove()
            self.body.grid()
            self.help_button.configure(text="Help")
            return
        if not self.help:
            self.help = HelpView(self, self.root, self.calc.folder / f"{self.calc.name}.md", fallback=self.calc.doc)
            self.help.grid(row=1, column=0, sticky="nsew")
        self.body.grid_remove()
        self.help.grid()
        self.help_button.configure(text="Back to calculator")

    def on_show(self):
        if self.calc.panel:
            for n in ("on_show", "focus_calc"):
                getattr(self.body, n, lambda: None)()


class HelpView(ttk.Frame):
    """A Markdown page."""

    def __init__(self, parent, root, path, fallback="", whole=False):
        super().__init__(parent)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        k = root.k
        box, t = text_box(self, root, wrap="word", font=(root.ui, 11), padx=round(24 * k), pady=round(16 * k), cursor="arrow", width=20, height=8)
        box.grid(row=0, column=0, sticky="nsew")
        md = path.read_text(encoding="utf-8") if path.exists() else fallback
        if not whole:                                                   # the window already shows the inputs and the answer
            md = markdown.without(md, ("Inputs", "Example", "Running it"))
            md = md.split("\n\n", 2)[2] if md.startswith("# ") else md     # title and summary are above
        markdown.show(t, md, path.parent, root)
        t.configure(state="disabled")
        t.bind("<Button-1>", lambda e: t.focus_set())


class DocPage(ttk.Frame):
    """A page from the reference shelf."""

    def __init__(self, parent, page, root):
        k = root.k
        super().__init__(parent, padding=(round(16 * k), round(10 * k), round(14 * k), round(12 * k)))
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)
        ttk.Label(self, text=page.title, style="Title.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(self, text=page.summary, style="Soft.TLabel").grid(row=1, column=0, sticky="w", pady=(0, round(10 * k)))
        v = HelpView(self, root, page.path)
        v.grid(row=2, column=0, sticky="nsew")

    def on_show(self):
        pass


# ---- the main window -------------------------------------------------------------------
class GroupTab(ttk.Frame):
    def __init__(self, parent, group, root):
        super().__init__(parent)
        self.root, self.group, self.pages, self.current, self.items = root, group, {}, None, {}
        k = root.k
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        side = ttk.Frame(self, padding=(round(10 * k), round(10 * k), 0, round(10 * k)), width=round(290 * k))
        side.grid(row=0, column=0, sticky="ns")
        side.grid_propagate(False)
        side.columnconfigure(0, weight=1)
        side.rowconfigure(1, weight=1)
        self.find = tk.StringVar(self)
        e = ttk.Entry(side, textvariable=self.find)
        e.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 6))
        self.entry = e
        self.hint = tk.Label(e, text="Search", fg="#8a949e", bg="#ffffff", bd=0, padx=0, pady=0)
        self.hint.bind("<Button-1>", lambda ev: e.focus_set())
        self.find.trace_add("write", lambda *a: (self.hint_update(), self.fill()))
        e.bind("<FocusIn>", lambda ev: self.hint_update(True))
        e.bind("<FocusOut>", lambda ev: self.hint_update(False))
        e.bind("<Return>", lambda ev: self.first())
        e.bind("<Down>", lambda ev: (self.tree.focus_set(), self.first()))
        e.bind("<Escape>", lambda ev: self.find.set(""))
        self.tree = tv = ttk.Treeview(side, show="tree", selectmode="browse", columns=("name",))
        tv.column("#0", width=round(250 * k), stretch=True)
        tv.column("name", width=0, stretch=False)
        tv.configure(displaycolumns=())
        tv.grid(row=1, column=0, sticky="nsew")
        sb = ttk.Scrollbar(side, command=tv.yview)
        sb.grid(row=1, column=1, sticky="ns")
        tv.configure(yscrollcommand=sb.set)
        tv.tag_configure("group", foreground=SOFT, font=(root.ui, 9, "bold"))
        tv.bind("<<TreeviewSelect>>", self.chosen)
        self.info = ttk.Label(side, style="Small.TLabel", wraplength=round(260 * k), justify="left")
        self.info.grid(row=2, column=0, columnspan=2, sticky="w", pady=(6, 0))
        self.all = sorted(discover.calculators(group), key=lambda c: c.title.lower())
        self.docs = sorted(discover.pages(group), key=lambda p: p.title.lower())
        self.fill()
        self.after_idle(self.hint_update)

    def hint_update(self, focus=None):
        focus = self.entry == self.focus_get() if focus is None else focus
        if self.find.get() or focus:
            self.hint.place_forget()
        else:
            self.hint.place(x=round(6 * self.root.k), rely=.5, anchor="w")

    def fill(self):
        tv = self.tree
        words = self.find.get().lower().split()
        tv.delete(*tv.get_children())
        self.items = {}
        hit = lambda c: all(w in f"{c.title} {c.name} {c.summary}".lower() for w in words)
        cs, ds = [c for c in self.all if hit(c)], [d for d in self.docs if hit(d)]
        for c in cs:
            self.items[tv.insert("", "end", text=c.title)] = c
        if ds:
            h = tv.insert("", "end", text="REFERENCE", tags="group", open=True)
            for d in ds:
                self.items[tv.insert(h, "end", text=d.title)] = d
        self.info.configure(text=f"{len(cs)} calculator{'' if len(cs) == 1 else 's'}" + (f", {len(ds)} reference page{'' if len(ds) == 1 else 's'}" if ds else "") + (" found" if words else ""))
        for i, c in self.items.items():
            if c is self.current:
                tv.selection_set(i)
                tv.see(i)

    def first(self):
        i = next(iter(self.items), None)
        if i:
            self.tree.selection_set(i)
            self.tree.focus(i)
            self.tree.see(i)

    def chosen(self, _=None):
        sel = self.tree.selection()
        if sel and sel[0] in self.items:
            self.open(self.items[sel[0]])

    def open(self, item):
        if item is self.current:
            return
        if self.current:
            self.pages[self.current].grid_remove()
        self.current = item
        if item not in self.pages:
            self.pages[item] = (DocPage if isinstance(item, discover.Page) else CalcPage)(self, item, self.root)
        self.pages[item].grid(row=0, column=1, sticky="nsew")
        self.pages[item].on_show()

    def select(self, name):
        """Open a calculator or reference page by its program name."""
        self.find.set("")
        for i, c in self.items.items():
            if c.name == name:
                self.tree.selection_set(i)
                self.tree.see(i)
                self.chosen()
                return True
        return False


class App:
    def __init__(self, start=None):
        self.root = root = make_root(APP)
        root.withdraw()
        place_window(root, 1240, 800)
        self.book = ttk.Notebook(root)
        self.book.pack(fill="both", expand=True, padx=round(6 * root.k), pady=(round(6 * root.k), round(4 * root.k)))
        self.tabs = []
        for g, title in discover.GROUPS:
            hold = ttk.Frame(self.book)
            hold.group, hold.tab = g, None
            self.book.add(hold, text=title)
            self.tabs.append(hold)
        self.book.bind("<<NotebookTabChanged>>", lambda e: self.fill())
        about = ttk.Label(root, text="About", style="Link.TLabel", cursor="hand2")
        about.place(relx=1, x=-round(16 * root.k), y=round(14 * root.k), anchor="ne")
        about.bind("<Button-1>", lambda e: messagebox.showinfo(APP, ABOUT, parent=root))
        root.bind("<Control-f>", lambda e: self.tab().entry.focus_set())
        root.bind("<F1>", lambda e: self.help())
        if not (start and self.goto(start)):
            t = self.fill()
            t.first()
            t.chosen()
        root.deiconify()

    def fill(self):
        """Build a tab the first time it is shown."""
        h = self.tabs[self.book.index("current")]
        if not h.tab:
            h.tab = GroupTab(h, h.group, self.root)
            h.tab.pack(fill="both", expand=True)
        if not h.tab.current:
            h.tab.after_idle(lambda: h.tab.current or h.tab.first())
        return h.tab

    tab = fill

    def goto(self, name):
        for i, (g, _) in enumerate(discover.GROUPS):
            if any(p.stem == name for p in (discover.ROOT / g).glob("*/*.md")):
                self.book.select(i)
                return self.fill().select(name)
        return False

    def help(self):
        p = self.tab().pages.get(self.tab().current)
        if isinstance(p, CalcPage):
            p.toggle_help()

    def run(self):
        self.root.mainloop()


def run_single(calc):
    """One calculator in a window of its own (python name.py)."""
    root = make_root(calc.title)
    place_window(root, 980, 700)
    p = CalcPage(root, calc, root)
    p.pack(fill="both", expand=True)
    p.on_show()
    root.bind("<F1>", lambda e: p.toggle_help())
    root.mainloop()
