"""Cut single characters from album pages using rough boxes read off the grid previews.

picks file lines:  <char> <page> <x0> <y0> <x1> <y1>      (coords in the 1100-px-wide grid preview; # comments ok)
The rough box is refined to the light strokes inside it, made square on the stone colour and saved as WebP
(480x480, light strokes on dark stone = the original rubbing look).  A contact sheet is written for checking.

usage: python cut.py <pages_dir> <picks.txt> <out_img_dir> <sheet.jpg>
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy.ndimage import label, binary_opening

W = 1100

def otsu(a):
    h, _ = np.histogram(a, 256, (0, 256)); p = h / max(1, h.sum()); w = np.cumsum(p); mu = np.cumsum(p * np.arange(256))
    with np.errstate(divide='ignore', invalid='ignore'):
        sb = (mu[-1] * w - mu) ** 2 / (w * (1 - w))
    return int(np.nanargmax(sb))

def strokes(g, box, soft=0):
    """mask of the character's strokes inside the rough box (paper patches and neighbours' tips dropped)"""
    from scipy.ndimage import binary_dilation
    x0, y0, x1, y1 = box
    win = g[y0:y1, x0:x1].astype(np.float32)
    if soft:                                   # worn, grainy rubbing: smooth before thresholding
        from scipy.ndimage import gaussian_filter, binary_closing
        win = gaussian_filter(win, soft * max(1, (x1 - x0) / 260))
    t = otsu(win)
    m = binary_opening(win > t, iterations=1)
    if soft: m = binary_closing(m, iterations=2)
    lab, n = label(m)
    h, w = m.shape
    keep = np.zeros(n + 1, bool)
    for k in range(1, n + 1):
        ys, xs = np.where(lab == k)
        a = len(ys)
        if a < 30: continue
        bh, bw = ys.max() - ys.min() + 1, xs.max() - xs.min() + 1
        fill = a / (bh * bw)
        if fill > 0.55 and a > 0.025 * h * w: continue                  # flat paper patch
        touches = (ys.min() == 0) + (xs.min() == 0) + (ys.max() == h - 1) + (xs.max() == w - 1)
        cy, cx = ys.mean() / h, xs.mean() / w
        central = .12 < cy < .88 and .12 < cx < .88
        if not central and (touches or a < 0.004 * h * w): continue       # stroke tip of a neighbour / speck
        if touches >= 2 and a > 0.06 * h * w and fill > 0.35: continue   # big blob in a corner
        keep[k] = True
    return keep[lab], t

def cut(page_path, rough, size=480, soft=0):
    from scipy.ndimage import binary_dilation, gaussian_filter
    im = Image.open(page_path).convert('L'); g = np.asarray(im)
    k = im.width / W
    x0, y0, x1, y1 = [int(round(v * k)) for v in rough]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.width, x1), min(im.height, y1)
    m, t = strokes(g, (x0, y0, x1, y1), soft)
    win = g[y0:y1, x0:x1].astype(np.float32)
    if soft:
        bl = gaussian_filter(win, soft * 0.8 * max(1, (x1 - x0) / 260))
        win = 0.35 * win + 0.65 * bl            # tame the grain, keep a little texture
        t = otsu(win)
    dark = win[win < t]
    stone = float(np.median(dark)) if dark.size else 30.0
    if not m.any(): m = win > t
    ys, xs = np.where(m)
    by0, by1, bx0, bx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    # keep the original rubbing texture near the strokes, flatten the rest to stone colour
    near = binary_dilation(m, iterations=max(2, int(max(x1 - x0, y1 - y0) * 0.02)))
    soft = gaussian_filter(near.astype(np.float32), 2.0)
    out = win * soft + stone * (1 - soft)
    out = out[by0:by1, bx0:bx1]
    bh, bw = out.shape
    pad = int(max(bw, bh) * 0.12); s = max(bw, bh) + 2 * pad
    sq = np.full((s, s), stone, np.float32)
    oy, ox = (s - bh) // 2, (s - bw) // 2
    sq[oy:oy + bh, ox:ox + bw] = out
    img = Image.fromarray(np.clip(sq, 0, 255).astype(np.uint8))
    img = ImageOps.autocontrast(img, cutoff=0.5).resize((size, size), Image.LANCZOS)
    return img

def cut_raw(page_path, rough, size=480, soft=1.0):
    """exact box of a dense whole-stele rubbing, edges feathered into stone colour, padded square; lightly denoised"""
    from scipy.ndimage import median_filter, gaussian_filter
    im = Image.open(page_path).convert('L'); k = im.width / W
    x0, y0, x1, y1 = [int(round(v * k)) for v in rough]
    c = np.asarray(im.crop((x0, y0, x1, y1))).astype(np.float32)
    c = median_filter(c, size=3)
    if soft: c = gaussian_filter(c, soft * max(1, c.shape[1] / 200) * 0.6)
    stone = float(np.percentile(c, 30))
    h, w = c.shape; f = max(2, int(min(h, w) * 0.07))
    ry = np.minimum(np.arange(h), np.arange(h)[::-1]) / f; rx = np.minimum(np.arange(w), np.arange(w)[::-1]) / f
    a = np.clip(np.minimum.outer(ry, rx), 0, 1)
    c = c * a + stone * (1 - a)
    side = int(max(h, w) * 1.12)
    sq = np.full((side, side), stone, np.float32)
    sq[(side - h) // 2:(side - h) // 2 + h, (side - w) // 2:(side - w) // 2 + w] = c
    lo, hi = np.percentile(c, 72), np.percentile(c, 99.4)          # levels: speckled stone -> dark, strokes -> bright
    sq = np.clip((sq - lo) / max(1, hi - lo), 0, 1) ** 1.35 * 238 + 10
    # drop small bright specks (stone texture); strokes are large connected shapes
    from scipy.ndimage import label as _label, binary_dilation as _dil, gaussian_filter as _gf
    br = sq > 70
    lab, n = _label(br)
    if n:
        sizes = np.bincount(lab.ravel()); keep = sizes > sq.size * 0.0025; keep[0] = False
        m = _dil(keep[lab], iterations=2)
        a = _gf(m.astype(np.float32), 1.5)
        sq = sq * a + 10 * (1 - a)
    img = Image.fromarray(sq.astype(np.uint8))
    return img.resize((size, size), Image.LANCZOS)

if __name__ == '__main__':
    pages, picks, outdir, sheet = sys.argv[1:5]
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for ln in open(picks, encoding='utf-8'):
        ln = ln.split('#')[0].strip()
        if not ln: continue
        c, p, *b = ln.split()
        rows.append((c, p, [int(v) for v in b[:4]]))
    tiles = []
    src = {}
    for c, p, b in rows:
        im = (cut_raw if os.environ.get('RAW') else cut)(os.path.join(pages, p + '.jpg'), b, soft=float(os.environ.get('SOFT', 0)))
        name = f'{ord(c):x}.webp'
        if name in src: name = f'{ord(c):x}_{sum(1 for v in src if v.startswith(f"{ord(c):x}"))}.webp'
        im.save(os.path.join(outdir, name), quality=82)
        src[name] = dict(c=c, page=p, box=b)
        tiles.append((c + ' ' + p, im))
    json.dump(src, open(os.path.join(outdir, '..', 'source_map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    # contact sheet
    n = len(tiles); cols = 10; T = 120
    sh = Image.new('RGB', (cols * T, ((n + cols - 1) // cols) * (T + 22)), 'white'); d = ImageDraw.Draw(sh)
    try: f = ImageFont.truetype('msyh.ttc', 14)
    except Exception: f = None
    for i, (lab, im) in enumerate(tiles):
        x, y = (i % cols) * T, (i // cols) * (T + 22)
        sh.paste(im.resize((T - 6, T - 6)).convert('RGB'), (x + 3, y + 3)); d.text((x + 4, y + T - 2), lab, fill='black', font=f)
    sh.save(sheet, quality=85)
    print(n, 'chars')
