"""Shows the Markdown used by this project's help pages in a Tk text box."""
import re
import tkinter as tk
import webbrowser
from tkinter import font as tkfont

INK, SOFT, BLUE = "#1f2933", "#66727f", "#1b64be"
INLINE = re.compile(r"(`[^`]+`|\*\*.+?\*\*|(?<![\w*])\*[^*\s](?:[^*]*[^*\s])?\*(?!\w)|\[[^\]]+\]\([^)\s]+\)|https?://[^\s<>)]+[^\s<>).,;:])")


def without(md, sections):
    """Leave out the named '## ' sections."""
    parts = re.split(r"(?m)^(?=## )", md)
    return "".join(p for p in parts if p.split("\n", 1)[0][3:].strip() not in sections or not p.startswith("## "))


def unescape(s):
    return re.sub(r"\\([\\`*_{}\[\]()#+\-.!<>|])", r"\1", s)


def blocks(md):
    """Split Markdown into (kind, content) blocks."""
    ls, i, out = md.split("\n"), 0, []
    while i < len(ls):
        l = ls[i]
        if l.startswith("```"):
            j = next((n for n in range(i + 1, len(ls)) if ls[n].startswith("```")), len(ls))
            out.append(("code", "\n".join(ls[i + 1:j])))
            i = j + 1
        elif not l.strip():
            i += 1
        elif m := re.match(r"(#+) (.*)", l):
            out.append(("h" + str(min(3, len(m[1]))), m[2]))
            i += 1
        elif l.strip() == "---":
            out.append(("rule", ""))
            i += 1
        elif m := re.fullmatch(r"!\[(.*?)\]\((.*?)\)", l.strip()):
            out.append(("image", (m[1], m[2])))
            i += 1
        elif l.startswith("|"):
            j = i
            while j < len(ls) and ls[j].startswith("|"):
                j += 1
            rows = [[unescape(c.strip()) for c in re.split(r"(?<!\\)\|", r.strip().strip("|"))] for r in ls[i:j]]
            out.append(("table", [r for r in rows if not all(re.fullmatch(r":?-+:?", c) for c in r)]))
            i = j
        else:
            kind = "item" if re.match(r"([*-]|\d+\.) ", l) else "quote" if l.startswith(">") else "para"
            j = i + 1
            while j < len(ls) and ls[j].strip() and not re.match(r"([*-]|\d+\.) |#+ |```|\||!\[|>\s*$", ls[j]):
                j += 1
            t = " ".join(x.strip().removeprefix(">").strip() for x in ls[i:j])
            if t:
                out.append((kind, t))
            i = j
    return out


def show(t, md, folder, root):
    """Write md into the Text widget t. Pictures come from folder; SVG diagrams are left out."""
    k, ui, mono = root.k, root.ui, root.mono
    px = lambda n: round(n * k)
    t.tag_configure("para", spacing1=px(2), spacing3=px(8), spacing2=px(2), foreground=INK)
    t.tag_configure("h1", font=(ui, 18, "bold"), spacing1=px(6), spacing3=px(8))
    t.tag_configure("h2", font=(ui, 14, "bold"), spacing1=px(14), spacing3=px(6))
    t.tag_configure("h3", font=(ui, 12, "bold"), spacing1=px(10), spacing3=px(5))
    t.tag_configure("code", font=(mono, 10), background="#f3f5f8", lmargin1=px(12), lmargin2=px(12), wrap="none")
    t.tag_configure("cell", font=(mono, 10), wrap="none")
    t.tag_configure("tick", font=(mono, 10), background="#eef1f5")
    t.tag_configure("bold", font=(ui, 11, "bold"))
    t.tag_configure("em", font=(ui, 11, "italic"))
    t.tag_configure("quote", lmargin1=px(22), lmargin2=px(22), foreground="#3f4b57", spacing3=px(8))
    t.tag_configure("item", lmargin1=px(8), lmargin2=px(26), spacing3=px(4), tabs=(px(26),))
    t.tag_configure("soft", foreground=SOFT, font=(ui, 9), spacing3=px(10))
    t.tag_configure("rule", font=(ui, 4), spacing1=px(6), spacing3=px(6))
    t.pictures = []
    n = 0

    def inline(s, tag):
        nonlocal n
        s = re.sub(r"\\([\\`*_\[\]<>|#+.])", lambda m: chr(0xE000 + ord(m[1])), s)        # protect escaped characters
        back = lambda x: re.sub("[-]", lambda m: chr(ord(m[0]) - 0xE000), x)
        for part in INLINE.split(s):
            if not part:
                continue
            if part[0] == "`" and len(part) > 2:
                t.insert("end", back(part[1:-1]), (tag, "tick"))
            elif part.startswith("**") and len(part) > 4:
                t.insert("end", back(part[2:-2]), (tag, "bold"))
            elif part[0] == "*" and len(part) > 2:
                t.insert("end", back(part[1:-1]), (tag, "em"))
            elif part.startswith("http") or re.fullmatch(r"\[[^\]]+\]\([^)]+\)", part):
                m = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", part)
                text, url = (m[1], m[2]) if m else (part, part)
                if url.startswith("http"):
                    n += 1
                    link = f"link{n}"
                    t.tag_configure(link, foreground=BLUE, underline=True)
                    t.tag_bind(link, "<Button-1>", lambda e, u=url: webbrowser.open(u))
                    t.tag_bind(link, "<Enter>", lambda e: t.configure(cursor="hand2"))
                    t.tag_bind(link, "<Leave>", lambda e: t.configure(cursor="arrow"))
                    t.insert("end", back(text), (tag, link))
                else:
                    t.insert("end", back(text), tag)
            else:
                t.insert("end", back(part), tag)

    for kind, c in blocks(md):
        if kind in ("h1", "h2", "h3"):
            t.insert("end", unescape(c) + "\n", kind)
        elif kind in ("para", "quote"):
            inline(c, kind)
            t.insert("end", "\n", kind)
        elif kind == "item":
            m = re.match(r"([*-]|\d+\.) +(.*)", c, re.S)
            t.insert("end", ("•" if m[1] in "*-" else m[1]) + "\t", "item")
            inline(m[2], "item")
            t.insert("end", "\n", "item")
        elif kind == "code":
            t.insert("end", c + "\n", "code")
            t.insert("end", "\n", "rule")
        elif kind == "rule":
            t.insert("end", "\n", "rule")
        elif kind == "table":
            w = [max(len(r[i]) if i < len(r) else 0 for r in c) for i in range(max(map(len, c)))]
            t.insert("end", "\n".join("  ".join(x.ljust(a) for x, a in zip(r, w)).rstrip() for r in c) + "\n\n", "cell")
        elif kind == "image" and c[1].endswith(".png") and (folder / c[1]).exists():
            img = tk.PhotoImage(master=t, file=str(folder / c[1]))
            f = -(-img.width() // round(760 * k))
            if f > 1:
                img = img.subsample(f)
            t.pictures.append(img)                                         # Tk drops pictures that nothing refers to
            t.image_create("end", image=img, padx=px(4), pady=px(6))
            t.insert("end", "\n")
            t.insert("end", c[0] + "\n", "soft")
