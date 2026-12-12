"""Choose blocks that add up to a height, using as few as possible (SPACEBLK, GAGEBLK, SINEBAR, MTAPER)."""
from .drawing import PART, PART2

# the standard 81-piece inch set, in units of 0.0001 in
SET81 = ([1001 + i for i in range(9)] + [1010 + 10 * i for i in range(49)]
         + [500 * i for i in range(1, 20)] + [10000, 20000, 30000, 40000])


def pick(sizes, want, most=12, tick=lambda: None):
    """Fewest whole-number sizes (each used once) totalling `want`, largest first, or None.

    reach[k] is a bit set: bit s is on when k of the blocks seen so far can total s.
    """
    if want <= 0:
        return None
    sizes = sorted((s for s in sizes if 0 < s <= want), reverse=True)
    mask = (1 << (want + 1)) - 1
    reach, history = [1] + [0] * most, []
    for s in sizes:
        tick()
        history.append(reach)
        reach = [reach[0]] + [(reach[k] | reach[k - 1] << s) & mask for k in range(1, most + 1)]
    k = next((k for k in range(1, most + 1) if reach[k] >> want & 1), None)
    if k is None:
        return None
    out = []
    for s, before in zip(reversed(sizes), reversed(history)):
        if before[k] >> want & 1:
            continue                        # can be made without this block
        out.append(s)
        want, k = want - s, k - 1
    return sorted(out, reverse=True)


def blocks(height):
    """Blocks from the 81-piece set (inches) totalling `height` rounded to 0.0001 in, or None."""
    got = pick(SET81, round(height * 1e4))
    return [x / 1e4 for x in got] if got else None


def label(x):
    return f"{x:.4f}".rstrip("0").rstrip(".")


def report(out, height):
    """Add the block list to a result; returns the blocks."""
    b = blocks(height) if 0.05 <= height < 40 else None
    if not b:
        out.warn("That height cannot be built from the standard 81-piece set (smallest block 0.05 in).")
        return []
    out.main("Gauge blocks (81-piece set)", " + ".join(label(x) for x in b))
    out.value("Total of blocks", sum(b), "in")
    if abs(sum(b) - height) > 5e-7:
        out.value("Blocks differ from exact height by", f"{sum(b) - height:+.6f}", "in")
    return b


def draw_stack(g, b, x0, y0, width):
    """Draw the stack, largest at the bottom, with labels alongside."""
    y = y0
    for i, s in enumerate(b):
        g.rect(x0, y, x0 + width, y + s, PART if i % 2 else PART2)
        g.text(x0 + width, y + s / 2, label(s), dx=10, anchor="w", size=11)
        y += s
    return y
