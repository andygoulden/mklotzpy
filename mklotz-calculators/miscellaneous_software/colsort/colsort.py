"""
Sort a table on any of its columns, into alphabetical or numerical order.

The data starts with a description of the table:

1. the number of columns
2. one line for each column: `a` for alphabetic or `n` for numeric
3. the number of the column to sort on
4. `i` for increasing or `d` for decreasing

Then come the lines of the table, with commas between the columns. Anything after a semicolon is a comment. You can also choose the column and direction with the boxes above the data.

The example lists the thermal expansion or a similar property of various materials.

### How it works

Upper and lower case letters are treated alike. Lines with equal values stay in their original order.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def table(text):
    rows = []
    for l in data_section(text).split("\n"):
        l = l.split(";")[0].rstrip()
        if l.strip():
            rows.append([c.strip() for c in l.replace("\t", ",").split(",")])
    need(rows and atof(rows[0][0]) >= 1, "The first line of data should be the number of columns.")
    n = int(atof(rows[0][0]))
    need(len(rows) > n + 3, "The data is too short. It needs the column types, the column to sort on, the direction and then the table.")
    kinds = ["a" if r[0].lower().startswith("a") else "n" for r in rows[1:n + 1]]
    return n, kinds, int(atof(rows[n + 1][0])), "i" if rows[n + 2][0].lower().startswith("i") else "d", [(r + [""] * n)[:n] for r in rows[n + 3:]]


def compute(v, out):
    n, kinds, _, _, rows = table(v.data)
    need(1 <= v.col <= n, f"The column to sort on must be from 1 to {n}.")
    c = v.col - 1
    key = (lambda r: r[c].lower()) if kinds[c] == "a" else (lambda r: atof(r[c]))
    rows = sorted(rows, key=key, reverse=v.way == "d")
    out.value("Columns", n)
    out.value("Lines", len(rows))
    out.table([f"Column {i + 1}" for i in range(n)], rows, 0,
              f"Sorted on column {v.col}, {'increasing' if v.way == 'i' else 'decreasing'} {'alphabetical' if kinds[c] == 'a' else 'numerical'} order")
    out.rows, out.kinds = rows, kinds


def draw(v, out):
    k = out.kinds
    if "n" not in k or not 2 <= len(out.rows) <= 45:
        return None
    c = v.col - 1 if k[v.col - 1] == "n" else k.index("n")
    vals = [atof(r[c]) for r in out.rows]
    if min(vals) < 0 or max(vals) <= 0:
        return None
    g = Drawing(f"Column {c + 1} in sorted order", equal=False)
    n = len(vals)
    for i, x in enumerate(vals):
        g.rect(0, -i - .78, x, -i - .22, PART, SOFT, 1)
        if "a" in k:
            g.text(0, -i - .5, out.rows[i][k.index("a")], dx=-8, anchor="e", size=11 if n < 30 else 9)
        g.text(x, -i - .5, fg(x), dx=6, anchor="w", size=11 if n < 30 else 9)
    return g


calc = Calculator(
    "Sort a table on any column",
    "Alphabetical or numerical sorting of multi-column data.",
    [Int("col", "Column to sort on", lambda v: table(v.data)[2]), Choice("way", "Order", [("i", "Increasing"), ("d", "Decreasing")], lambda v: table(v.data)[3]),
     Data("data", "Table", "COLSORT.DAT", height=16)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
