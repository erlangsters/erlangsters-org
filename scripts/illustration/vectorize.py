#!/usr/bin/env python3
"""
Erlangsters illustration pipeline: generated raster -> palette-snapped PNG -> 2-layer SVG.

Cleaned, reusable merge of tools/process.py (palette snap) and tools/vectorize.py
(potrace per colour layer) that produced hero H2. Output is always two filled paths:
  crimson #c2234e  (drawn first, underneath)
  cream   #f5efdf  (drawn second, on top)
Everything that was the dark background #171414 becomes transparent, so the page
background shows through (this is what makes the "carved" linocut look).

Requires: numpy, scipy, pillow, potracer   (pip install numpy scipy pillow potracer)

Usage
  # full pipeline from a generated image (any size, ideally >= 1024 px)
  python vectorize.py raw.jpg --final out_hero.png --svg out_hero.svg --size 1120x1212

  # only vectorize an already palette-snapped transparent PNG
  python vectorize.py snapped.png --svg out.svg

  # square logo canvas
  python vectorize.py raw.jpg --final logo.png --svg logo.svg --size 1024x1024

Options
  --pad 0.02        margin around the artwork as a fraction of its longer side
  --sigma 1.0       smoothing of the colour masks before tracing (higher = smoother, less detail)
  --turd 12         potrace: drop specks smaller than this many pixels
  --opttol 0.4      potrace: curve optimisation tolerance (higher = fewer curves, smaller file)
  --no-underlap     do not grow crimson 2 px under the cream layer (underlap avoids hairline gaps)
"""
import argparse
import sys

import numpy as np
import potrace
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

BG = (0x17, 0x14, 0x14)   # label 0 -> transparent
CR = (0xC2, 0x23, 0x4E)   # label 1 -> crimson
CM = (0xF5, 0xEF, 0xDF)   # label 2 -> cream
PAL = np.array([BG, CR, CM], dtype=np.float32)


# ---------------------------------------------------------------- palette snap
def despeckle(lab, minarea=160):
    """Replace connected specks smaller than minarea with the nearest other label."""
    lab = lab.copy()
    for _ in range(2):
        for k in range(3):
            cc, n = ndi.label(lab == k)
            if n == 0:
                continue
            areas = ndi.sum(np.ones_like(cc), cc, range(1, n + 1))
            small = np.where(areas < minarea)[0] + 1
            if len(small) == 0:
                continue
            m = np.isin(cc, small)
            _, ind = ndi.distance_transform_edt(lab == k, return_indices=True)
            lab[m] = lab[ind[0][m], ind[1][m]]
    return lab


def snap(path, scale=2):
    """Upscale 2x, force every pixel to the nearest of the 3 palette colours, denoise."""
    im = Image.open(path).convert("RGB")
    im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
    a = np.asarray(im, dtype=np.float32)
    lab = ((a[:, :, None, :] - PAL[None, None]) ** 2).sum(-1).argmin(-1).astype(np.uint8)
    # anti-aliased cream/dark edge pixels are neutral; crimson is chromatic.
    # Don't let neutral edge pixels become crimson.
    chroma = a[..., 0] - a[..., 1]
    lum = a.mean(-1)
    bad = (lab == 1) & (chroma < 85)
    lab[bad] = np.where(lum[bad] > 120, 2, 0)
    L = Image.fromarray(lab * 100).filter(ImageFilter.ModeFilter(5))  # remove speckle
    lab = (np.asarray(L) // 100).astype(np.uint8)
    return despeckle(lab)


def to_rgba(lab):
    out = np.zeros(lab.shape + (4,), np.uint8)
    for i, c in enumerate([BG, CR, CM]):
        out[lab == i, :3] = c
    out[..., 3] = 255
    out[lab == 0, 3] = 0  # background -> transparent
    return Image.fromarray(out, "RGBA")


def fit(img, size, pad=0.02):
    """Crop to artwork, add padding, centre on a transparent canvas of the target aspect."""
    c = img.crop(img.getbbox())
    w, h = c.size
    p = int(max(w, h) * pad)
    W, H = w + 2 * p, h + 2 * p
    ratio = size[0] / size[1]
    if W / H < ratio:
        W = int(H * ratio)
    else:
        H = int(W / ratio)
    can = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    can.paste(c, ((W - w) // 2, (H - h) // 2), c)
    return can.resize(size, Image.LANCZOS)


# ---------------------------------------------------------------- vectorize
def masks(img, alpha=127):
    a = np.asarray(img.convert("RGBA")).astype(np.int32)
    vis = a[..., 3] > alpha
    dc = ((a[..., :3] - np.array(CR)) ** 2).sum(-1)
    dm = ((a[..., :3] - np.array(CM)) ** 2).sum(-1)
    return vis & (dc < dm), vis & (dm <= dc)


def smooth(mask, sigma):
    if sigma <= 0:
        return mask
    return ndi.gaussian_filter(mask.astype(np.float32), sigma) > 0.5


def path_d(mask, turd=12, opttol=0.4):
    pl = potrace.Bitmap(~mask).trace(turdsize=turd, alphamax=1.0, opticurve=True, opttolerance=opttol)
    d = []
    for c in pl:
        s = c.start_point
        d.append(f"M{s.x:.2f} {s.y:.2f}")
        for seg in c.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.2f} {seg.c.y:.2f}L{seg.end_point.x:.2f} {seg.end_point.y:.2f}")
            else:
                d.append(f"C{seg.c1.x:.2f} {seg.c1.y:.2f} {seg.c2.x:.2f} {seg.c2.y:.2f} "
                         f"{seg.end_point.x:.2f} {seg.end_point.y:.2f}")
        d.append("Z")
    return "".join(d)


def vectorize(img, sigma=1.0, turd=12, opttol=0.4, underlap=True):
    cr, cm = masks(img)
    cr, cm = smooth(cr, sigma), smooth(cm, sigma)
    if underlap:  # extend crimson 2 px underneath cream so no background seam shows
        cr = cr | (ndi.binary_dilation(cr, iterations=2) & cm)
    h, w = cr.shape
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'
            f'<path fill="#c2234e" fill-rule="evenodd" d="{path_d(cr, turd, opttol)}"/>'
            f'<path fill="#f5efdf" fill-rule="evenodd" d="{path_d(cm, turd, opttol)}"/></svg>')


def parse_size(s):
    w, h = s.lower().split("x")
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", help="generated raster (jpg/png) or palette-snapped transparent PNG")
    ap.add_argument("--final", help="write the palette-snapped transparent PNG here")
    ap.add_argument("--svg", help="write the 2-layer SVG here")
    ap.add_argument("--size", type=parse_size, help="canvas WxH for --final, e.g. 1120x1212 (hero) or 1024x1024")
    ap.add_argument("--pad", type=float, default=0.02)
    ap.add_argument("--sigma", type=float, default=1.0)
    ap.add_argument("--turd", type=int, default=12)
    ap.add_argument("--opttol", type=float, default=0.4)
    ap.add_argument("--no-underlap", action="store_true")
    a = ap.parse_args()
    if not a.final and not a.svg:
        ap.error("give --final and/or --svg")

    if a.size or a.final:
        snapped = fit(to_rgba(snap(a.src)), a.size or Image.open(a.src).size, a.pad)
        if a.final:
            snapped.save(a.final)
            print(f"{a.final}: {snapped.size[0]}x{snapped.size[1]} PNG")
        src_img = snapped
    else:
        src_img = Image.open(a.src)

    if a.svg:
        svg = vectorize(src_img, a.sigma, a.turd, a.opttol, not a.no_underlap)
        with open(a.svg, "w") as f:
            f.write(svg)
        print(f"{a.svg}: {len(svg.encode()) / 1024:.1f} KB")


if __name__ == "__main__":
    sys.exit(main())

