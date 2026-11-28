"""Overlay pick boxes (and an optional coordinate grid) on a page region to check them.

usage: python boxes.py <pages_dir> <picks.txt> <page> <x0> <y0> <x1> <y1> <out.jpg>
coords in 1100-wide preview units; grid lines every 25 units, labelled every 50.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

pages, picks, page = sys.argv[1:4]
X0, Y0, X1, Y1 = map(int, sys.argv[4:8]); out = sys.argv[8]
im = Image.open(f'{pages}/{page}.jpg').convert('RGB'); k = im.width / 1100
c = im.crop((int(X0 * k), int(Y0 * k), int(X1 * k), int(Y1 * k)))
z = min(900 / c.width, 1300 / c.height); c = c.resize((round(c.width * z), round(c.height * z)), Image.LANCZOS)
s = k * z
d = ImageDraw.Draw(c, 'RGBA'); f = ImageFont.truetype('arial.ttf', 14); fc = ImageFont.truetype('msyh.ttc', 16)
for x in range((X0 // 25 + 1) * 25, X1, 25):
    p = (x - X0) * s; d.line([(p, 0), (p, c.height)], fill=(0, 200, 255, 150 if x % 50 == 0 else 60))
    if x % 50 == 0: d.text((p + 2, 2), str(x), fill=(255, 230, 0), font=f, stroke_width=2, stroke_fill=(0, 0, 0))
for y in range((Y0 // 25 + 1) * 25, Y1, 25):
    p = (y - Y0) * s; d.line([(0, p), (c.width, p)], fill=(0, 200, 255, 150 if y % 50 == 0 else 60))
    if y % 50 == 0: d.text((2, p + 2), str(y), fill=(255, 230, 0), font=f, stroke_width=2, stroke_fill=(0, 0, 0))
for ln in open(picks, encoding='utf-8'):
    ln = ln.split('#')[0].split()
    if len(ln) < 6 or ln[1] != page: continue
    x0, y0, x1, y1 = [int(v) for v in ln[2:6]]
    d.rectangle(((x0 - X0) * s, (y0 - Y0) * s, (x1 - X0) * s, (y1 - Y0) * s), outline=(255, 40, 40, 255), width=3)
    d.text(((x0 - X0) * s + 3, (y0 - Y0) * s + 1), ln[0], fill=(255, 60, 60), font=fc, stroke_width=2, stroke_fill=(255, 255, 255))
c.save(out, quality=85)
