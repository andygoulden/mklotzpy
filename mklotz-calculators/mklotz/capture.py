"""The PHOTO file: a text file that collects results. Used by PHOTO and by the window's
'Add to PHOTO file' button."""
import datetime
import os
import pathlib


def path():
    if os.environ.get("MKLOTZ_PHOTO"):                       # lets the tests use a scratch file
        return pathlib.Path(os.environ["MKLOTZ_PHOTO"])
    docs = pathlib.Path.home() / "Documents"
    return (docs if docs.is_dir() else pathlib.Path.home()) / "PHOTO.TXT"


def read():
    try:
        return path().read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def append(text, file=None, title=""):
    """Add text to the end of the PHOTO file (or another file) under a dated heading."""
    p = file or path()
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"===== {title + '   ' if title else ''}{stamp} =====\n{text.rstrip()}\n\n")
    return p


def screen():
    """Text now showing in this program's Windows console."""
    if os.name != "nt":
        raise OSError("Reading the screen works only in a Windows console.")
    import ctypes
    from ctypes import wintypes as w

    class Info(ctypes.Structure):
        _fields_ = [("size", w._COORD), ("cursor", w._COORD), ("attr", w.WORD), ("win", w.SMALL_RECT), ("most", w._COORD)]
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.restype = w.HANDLE
    k.CreateFileW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
    k.GetConsoleScreenBufferInfo.argtypes = [w.HANDLE, ctypes.POINTER(Info)]
    k.ReadConsoleOutputCharacterW.argtypes = [w.HANDLE, w.LPWSTR, w.DWORD, w._COORD, ctypes.POINTER(w.DWORD)]
    k.CloseHandle.argtypes = [w.HANDLE]
    h = k.CreateFileW("CONOUT$", 0xC0000000, 3, None, 3, 0, None)
    info = Info()
    if h in (None, w.HANDLE(-1).value) or not k.GetConsoleScreenBufferInfo(h, ctypes.byref(info)):
        raise OSError("There is no console window to read. Run this at a command prompt.")
    lines, n = [], w.DWORD()
    for y in range(info.win.Top, min(info.win.Bottom, info.cursor.Y) + 1):
        buf = ctypes.create_unicode_buffer(info.size.X + 1)
        k.ReadConsoleOutputCharacterW(h, buf, info.size.X, w._COORD(0, y), ctypes.byref(n))
        lines.append(buf.value.rstrip())
    k.CloseHandle(h)
    return "\n".join(lines).strip("\n")


def panel(parent, app=None):
    """Page showing the PHOTO file, with buttons to add to it, open it and clear it."""
    import tkinter as tk
    from tkinter import messagebox, ttk
    f = ttk.Frame(parent, padding=12)
    f.columnconfigure(0, weight=1)
    f.rowconfigure(2, weight=1)
    ttk.Label(f, text=f"Collected results are kept in {path()}").grid(row=0, column=0, sticky="w")
    bar = ttk.Frame(f)
    bar.grid(row=1, column=0, sticky="ew", pady=8)
    box = ttk.Frame(f)
    box.grid(row=2, column=0, sticky="nsew")
    box.columnconfigure(0, weight=1)
    box.rowconfigure(0, weight=1)
    text = tk.Text(box, font=("Consolas", 10), wrap="none", relief="flat", padx=10, pady=8, highlightthickness=1, highlightbackground="#d5dbe1")
    text.grid(row=0, column=0, sticky="nsew")
    sb = ttk.Scrollbar(box, command=text.yview)
    sb.grid(row=0, column=1, sticky="ns")
    text.config(yscrollcommand=sb.set)

    def refresh():
        text.config(state="normal")
        text.delete("1.0", "end")
        text.insert("1.0", read() or "Nothing has been collected yet.\n\nPress “Add to PHOTO file” under any calculator's results, or copy some text and press “Add from clipboard”.")
        text.config(state="disabled")
        text.see("end")

    def guard(fn):
        try:
            fn()
        except OSError as e:
            messagebox.showerror("PHOTO file", str(e), parent=f)
        refresh()

    def clip():
        try:
            t = f.clipboard_get()
        except tk.TclError:
            t = ""
        if t.strip():
            guard(lambda: append(t, title="Clipboard"))
        else:
            messagebox.showinfo("PHOTO file", "There is no text on the clipboard.", parent=f)

    def clear():
        if path().exists() and messagebox.askyesno("PHOTO file", "Delete everything collected so far? This cannot be undone.", icon="warning", default="no", parent=f):
            guard(lambda: path().unlink())

    def show():
        if path().exists():
            guard(lambda: os.startfile(path()))

    for t, c in (("Add from clipboard", clip), ("Open the file", show), ("Refresh", refresh), ("Clear…", clear)):
        ttk.Button(bar, text=t, command=c).pack(side="left", padx=(0, 6))
    f.on_show = refresh
    refresh()
    return f
