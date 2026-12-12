"""
Choose spacer blocks from *your own* set to make a given size. List the sizes you have in the data block, repeating a size if you
own more than one. Any units will do if you are consistent.

The default data is Marv's set of ground steel space blocks. `SPACEBLK.81` and `SPACEBLK.36`, for standard 81 and 36 piece
gauge-block sets, are in the same folder; press *Open* to load them.

### How it works

Sizes are taken to the nearest 0.0001. The original tried combinations of up to five blocks in turn. This version works out
every total that can be reached with one block, then two, and so on up to twelve, so it finds the smallest number of blocks, and knows
for certain when a size cannot be made.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gageblocks import pick, draw_stack, label


def compute(v, out):
    sizes = [atof(r[0]) for r in data_rows(v.data)]
    sizes = sorted((s for s in sizes if s > 0), reverse=True)
    need(sizes, "List the sizes of your blocks in the data.")
    out.value("Number of blocks in set", len(sizes))
    out.value("Total length of all blocks", sum(sizes))
    out.value("Largest and smallest", f"{label(sizes[0])} and {label(sizes[-1])}")
    x = round(v.x * 1e4)
    need(x >= round(sizes[-1] * 1e4), "That is smaller than the smallest block.")
    need(x <= round(sum(sizes) * 1e4), "That is larger than all the blocks together.")
    need(x < 2_000_000, "That is too large to search.")
    got = pick([round(s * 1e4) for s in sizes], x, tick=v.tick)
    out.b = [g / 1e4 for g in got] if got else []
    if got:
        out.main("Use blocks", " + ".join(label(b) for b in out.b))
        out.value("Total length", sum(out.b))
    else:
        out.warn("This size cannot be made from these blocks (using up to twelve of them).")


def draw(v, out):
    if not out.b:
        return None
    g = Drawing("The stack")
    top = draw_stack(g, out.b, 0, 0, sum(out.b) * .4)
    g.dim(0, 0, 0, top, fx(top), 16)
    return g


calc = Calculator(
    "Spacer blocks from your own set",
    "Fewest blocks from a list you provide that make a given size.",
    [Num("x", "Required spacer size", 0.104), Data("data", "Blocks you own, one size per line", "SPACEBLK.DAT", height=14)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
