"""Writes the Markdown page and diagram beside each calculator, and index.md.

    python tools/make_docs.py

The part of each page from "## Original notes" on is kept as it is, so it can be edited by hand.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from mklotz import capture, discover                                # noqa: E402
from mklotz.drawing import to_svg                                   # noqa: E402
from mklotz.spec import Data                                        # noqa: E402

NOTES = "## Original notes"
# examples whose normal starting values depend on today's date
GIVEN = {"doomsday": dict(d="7", m="12", y="1941"), "sun": dict(mode="noon", d="21", m="6", y="2026")}


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def page(c):
    given = GIVEN.get(c.name, {})
    v = c.resolve(given)
    out = c.compute(v)
    for old in c.folder.glob(f"{c.name}*.svg"):
        if re.fullmatch(re.escape(c.name) + r"(-\d)?", old.stem):
            old.unlink()
    md = [f"# {c.title}", c.summary, re.sub(r"(?m)^### ", "## ", c.doc)]
    for i, d in enumerate(c.drawings(v, out)):
        name = c.name + (f"-{i + 1}" if i else "") + ".svg"
        (c.folder / name).write_text(to_svg(d), encoding="utf-8", newline="\n")
        md.append(f"![{d.title or c.title}]({name})")
    if c.fields:
        rows = ["| Input | Starts as | Name |", "| --- | --- | --- |"]
        for f in c.fields:
            if isinstance(f, Data):
                start = f"data in `{f.file}`" if f.file else "built-in example"
            else:
                start = cell(f.text(getattr(v, f.name))) or "(blank)"
                start += f" {cell(f.unit)}" if f.unit and start != "(blank)" else ""
                if f.kind == "choice" and len(f.options) < 20:
                    start += "<br>*choices: " + ", ".join(cell(f"{l} (`{k}`)" if k != l else l) for k, l in f.options) + "*"
            rows.append(f"| {cell(f.label)}{'' if f.visible(v) else ' *(not always shown)*'} | {start} | `{f.name}` |")
        md += ["## Inputs", "\n".join(rows)]
        text = out.as_text().rstrip().split("\n")
        if len(text) > 44:
            text = text[:40] + ["..."]
        md += ["## Example", "With the starting values above:", "```text\n" + "\n".join(text) + "\n```"]
    md += ["## Running it", f"Choose it in the Windows program, or run `python {c.name}.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, "
           f"or give values directly: `python {c.name}.py name=value`." if c.fields and c.name != "photo" else f"Choose it in the Windows program, or run `python {c.name}.py`."]
    return "\n\n".join(md)


def notes(c):
    """Marv's notes: from the page already there, or from a freshly converted .notes.md file."""
    new, old = c.folder / f"{c.name}.notes.md", c.folder / f"{c.name}.md"
    if new.exists():
        t = new.read_text(encoding="utf-8").strip()
        new.unlink()
        return NOTES + "\n\n*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*\n\n" + t
    if old.exists():
        t = old.read_text(encoding="utf-8")
        return t[t.index("\n" + NOTES) + 1:].strip() if "\n" + NOTES in t else ""
    return ""


def main():
    capture.read = lambda: ""                                       # keep this user's own PHOTO file out of the page
    index = ["# Calculators", "Every calculator and reference page, by group. Each has its own page with a diagram, its inputs and an example."]
    n = 0
    for g, title in discover.GROUPS:
        index += [f"## {title}", "| | |\n| --- | --- |\n"]
        rows = []
        for c in discover.calculators(g):
            t, old = page(c), notes(c)
            pics = [p for p in sorted(c.folder.glob("*.png")) if len(list(c.folder.glob("*.py"))) == 1 or p.stem.startswith(c.name)]
            if not old and pics:
                old = NOTES
            for p in pics:
                if f"({p.name})" not in old:
                    old += f"\n\n![Marv's original drawing]({p.name})"
            (c.folder / f"{c.name}.md").write_text(t + ("\n\n" + old if old else "") + "\n", encoding="utf-8", newline="\n")
            rows.append(f"| [{c.name}]({g}/{c.folder.name}/{c.name}.md) | **{c.title}.** {c.summary} |")
            n += 1
        index[-1] += "\n".join(rows)
        p = discover.pages(g)
        if p:
            index += [f"### {title} reference pages", "| | |\n| --- | --- |\n" + "\n".join(f"| [{x.name}]({g}/{x.folder.name}/{x.name}.md) | **{x.title}.** {x.summary} |" for x in p)]
    (ROOT / "index.md").write_text("\n\n".join(index) + "\n", encoding="utf-8", newline="\n")
    print(n, "pages written")


if __name__ == "__main__":
    main()
