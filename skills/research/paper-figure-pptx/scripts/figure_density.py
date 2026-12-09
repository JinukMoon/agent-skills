"""Measure white space of a figure PNG against the 41 reference figures the user picked (2026-12-01).

usage: python figure_density.py fig1_final.png [fig2_final.png ...]

Reports, after trimming the outer white margin:
  white%      share of near-white pixels (plots are naturally 55-85 %; not a target by itself)
  maxRowGap%  tallest full-width blank band / figure height   (reference median 1.3, p90 3.3)
  sumRowGap%  all full-width blank bands / height              (reference median 2.9)
  maxColGap%  widest full-height blank band / figure width     (reference median 0.5, p90 2.5)
  sumColGap%  all full-height blank bands / width              (reference median 0.6)
A full-width blank band = a horizontal gutter nothing crosses; big ones mean rows that float apart.
"""
import sys
import numpy as np
from PIL import Image

REF = dict(maxRow=1.33, sumRow=2.89, maxCol=0.50, sumCol=0.59)   # medians of reference_figures/selection.json
P90 = dict(maxRow=3.27, sumRow=9.00, maxCol=2.46, sumCol=3.43)


def bands(v):
    out, run = [], 0
    for t in list(v) + [False]:
        if t:
            run += 1
        elif run:
            out.append(run)
            run = 0
    return out


def stat(path):
    im = np.asarray(Image.open(path).convert('L')).astype(float)
    wh = im > 245
    r = np.where(~wh.all(1))[0]
    c = np.where(~wh.all(0))[0]
    wh = wh[r[0]:r[-1] + 1, c[0]:c[-1] + 1]
    h, w = wh.shape
    rg, cg = bands(wh.all(1)), bands(wh.all(0))
    return dict(aspect=w / h, white=100 * wh.mean(), maxRow=100 * max(rg or [0]) / h, sumRow=100 * sum(rg) / h,
                maxCol=100 * max(cg or [0]) / w, sumCol=100 * sum(cg) / w)


if __name__ == '__main__':
    print(f"{'file':40s} aspect white%  maxRow sumRow maxCol sumCol   (ref median {REF})")
    for p in sys.argv[1:]:
        s = stat(p)
        flags = [k for k in REF if s[k] > P90[k]]
        print(f"{p[-40:]:40s} {s['aspect']:5.2f} {s['white']:6.1f}  {s['maxRow']:6.2f} {s['sumRow']:6.2f} "
              f"{s['maxCol']:6.2f} {s['sumCol']:6.2f}   {'OVER p90: ' + ','.join(flags) if flags else 'ok'}")
