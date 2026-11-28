"""Gridded preview of album pages, to read off rough character boxes.

usage: python grid.py <pages_dir> <out_dir> [page ...]
Preview is 1100 px wide; grid every 50 px (labels every 100).  Boxes in picks.txt use these preview coordinates.
"""
import sys, os, glob
from PIL import Image, ImageDraw, ImageFont

W = 1100
def grid(src, dst):
    im = Image.open(src).convert('RGB')
    k = W / im.width; im = im.resize((W, round(im.height * k)), Image.LANCZOS)
    d = ImageDraw.Draw(im, 'RGBA')
    try: f = ImageFont.truetype('arial.ttf', 15)
    except Exception: f = None
    for x in range(0, im.width, 50):
        d.line([(x, 0), (x, im.height)], fill=(0, 200, 255, 120 if x % 100 == 0 else 55), width=1)
        if x % 100 == 0: d.text((x + 2, 2), str(x), fill=(255, 230, 0), font=f, stroke_width=2, stroke_fill=(0, 0, 0))
    for y in range(0, im.height, 50):
        d.line([(0, y), (im.width, y)], fill=(0, 200, 255, 120 if y % 100 == 0 else 55), width=1)
        if y % 100 == 0: d.text((2, y + 2), str(y), fill=(255, 230, 0), font=f, stroke_width=2, stroke_fill=(0, 0, 0))
    im.save(dst, quality=82)

if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    pages = sys.argv[3:] or sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(src, 'p*.jpg')))
    for p in pages:
        grid(os.path.join(src, p + '.jpg'), os.path.join(out, p + '.jpg'))
    print(len(pages), 'pages')
