"""Extract the embedded full-resolution images of an NPM album PDF as pNN.jpg.

usage: python pdfpages.py <album.pdf> <out_dir> [max_width]
"""
import sys, os, io
import fitz
from PIL import Image

pdf, out = sys.argv[1], sys.argv[2]
maxw = int(sys.argv[3]) if len(sys.argv) > 3 else 2400
os.makedirs(out, exist_ok=True)
d = fitz.open(pdf); n = 0
for pg in d:
    imgs = pg.get_images(full=True)
    if not imgs: continue
    xref = max(imgs, key=lambda t: t[2] * t[3])[0]
    data = d.extract_image(xref)
    im = Image.open(io.BytesIO(data['image'])).convert('RGB')
    if im.width < 800: continue                        # metadata sheet / thumbnails
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    n += 1
    im.save(os.path.join(out, f'p{n:02d}.jpg'), quality=90)
    print(n, im.size)
