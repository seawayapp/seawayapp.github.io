"""Zoomed gridded view of part of a page; grid labels stay in 1100-wide preview coordinates.

usage: python zoomgrid.py <page.jpg> <x0> <y0> <x1> <y1> <out.jpg> [step=25]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, x0, y0, x1, y1, dst = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
step = int(sys.argv[7]) if len(sys.argv) > 7 else 25
im = Image.open(src).convert('RGB'); k = im.width / 1100
crop = im.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k)))
z = 1100 / crop.width if crop.width * 1100 / crop.width * crop.height / crop.width < 1400 else 1300 / crop.height
crop = crop.resize((round(crop.width * z), round(crop.height * z)), Image.LANCZOS)
s = crop.width / (x1 - x0)
d = ImageDraw.Draw(crop, 'RGBA'); f = ImageFont.truetype('arial.ttf', 14)
for x in range((x0 // step + 1) * step, x1, step):
    X = (x - x0) * s; d.line([(X, 0), (X, crop.height)], fill=(0, 200, 255, 140 if x % 100 == 0 else 70))
    d.text((X + 2, 2), str(x), fill=(255, 230, 0), font=f, stroke_width=2, stroke_fill=(0, 0, 0))
for y in range((y0 // step + 1) * step, y1, step):
    Y = (y - y0) * s; d.line([(0, Y), (crop.width, Y)], fill=(0, 200, 255, 140 if y % 100 == 0 else 70))
    d.text((2, Y + 2), str(y), fill=(255, 230, 0), font=f, stroke_width=2, stroke_fill=(0, 0, 0))
crop.save(dst, quality=85)
