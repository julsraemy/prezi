"""Annotate a Clover screenshot with the IIIF Image API / Presentation API regions.

Usage: python3 scripts/annotate-clover.py <screenshot.png> assets/iiif-apis-clover.png

Regions are fractions of the screenshot, measured on the Northwestern
"White bicycles" capture (Clover: title bar, image, thumbnail strip, About panel).
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
W, H = im.size
d = ImageDraw.Draw(im, "RGBA")
BOLD = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf"
s = W / 1834  # scale relative to the reference capture

RED, BLUE = (214, 39, 40), (31, 95, 214)


def box(fx0, fy0, fx1, fy1, col):
    d.rounded_rectangle([fx0 * W, fy0 * H, fx1 * W, fy1 * H], radius=int(10 * s), outline=col, width=int(7 * s))


def callout(fx, fy, col, title, bullets):
    tf = ImageFont.truetype(BOLD, int(33 * s))
    bf = ImageFont.truetype(BOLD, int(24 * s))
    pad = int(16 * s)
    lines = [(title, tf)] + [("• " + b, bf) for b in bullets]
    widths = [d.textlength(t, font=f) for t, f in lines]
    heights = [int(f.size * 1.35) for _, f in lines]
    bw, bh = max(widths) + 2 * pad, sum(heights) + 2 * pad
    x, y = fx * W, fy * H
    d.rounded_rectangle([x, y, x + bw, y + bh], radius=int(12 * s), fill=col + (235,))
    cy = y + pad
    for (t, f), h in zip(lines, heights):
        d.text((x + pad, cy), t, font=f, fill="white")
        cy += h


# Presentation API: title, About/Contents panel, thumbnail strip with labels and counter
box(0.005, 0.005, 0.735, 0.082, RED)
box(0.745, 0.008, 0.993, 0.992, RED)
box(0.005, 0.728, 0.735, 0.992, RED)
# Image API: the image itself
box(0.175, 0.083, 0.556, 0.716, BLUE)

callout(0.008, 0.25, RED, "Presentation API", ["Label & metadata", "Structure (contents)", "Sequence of canvases"])
callout(0.566, 0.30, BLUE, "Image API", ["Image pixels", "Deep zoom (tiles)"])
im.save(out)
print(out, im.size)
