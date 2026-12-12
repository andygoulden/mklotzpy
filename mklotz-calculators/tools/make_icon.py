"""Draws the icon (a spur gear with a calculator's equals sign): mklotz/icon.png and mklotz/icon.ico. Needs Pillow."""
import math
import pathlib

from PIL import Image, ImageDraw

S = 1024
OUT = pathlib.Path(__file__).resolve().parents[1] / "mklotz"


def gear(teeth=12):
    im = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(im)
    c, ro, rr = S / 2, S * .48, S * .385
    p = []
    for i in range(teeth):
        for off, r in ((-.27, rr), (-.15, ro), (.15, ro), (.27, rr)):
            a = 2 * math.pi * (i + off) / teeth
            p.append((c + r * math.sin(a), c - r * math.cos(a)))
    d.polygon(p, fill="#1f5f8b")
    r = S * .395
    d.ellipse((c - r, c - r, c + r, c + r), fill="#1f5f8b")
    r = S * .29
    d.ellipse((c - r, c - r, c + r, c + r), fill="#ffffff")
    for y in (-.085, .085):
        d.rounded_rectangle((c - S * .165, c + S * (y - .04), c + S * .165, c + S * (y + .04)), S * .025, fill="#d9822b")
    return im


if __name__ == "__main__":
    big = gear()
    big.resize((64, 64), Image.LANCZOS).save(OUT / "icon.png")
    big.resize((256, 256), Image.LANCZOS).save(OUT / "icon.ico", sizes=[(n, n) for n in (16, 20, 24, 32, 40, 48, 64, 128, 256)])
