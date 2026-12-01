"""Color + motion stats from extracted frames.
usage: python3 -I frame_stats.py RESEARCH_DIR"""
import sys, glob, os
import numpy as np
from PIL import Image
R = sys.argv[1]
print("== full-res samples: bg corners / darkest / brightest / mean / % px >200 / hue check")
for f in sorted(glob.glob(R + "/frames/full/*.png")):
    a = np.asarray(Image.open(f).convert("RGB")).astype(int)
    h, w, _ = a.shape
    corners = [a[5:40, 5:40], a[5:40, -40:-5], a[-40:-5, 5:40], a[-40:-5, -40:-5]]
    cm = [tuple(c.reshape(-1, 3).mean(0).round().astype(int)) for c in corners]
    sat = (a.max(2) - a.min(2))
    centre = a[h//2-60:h//2+60, w//2-60:w//2+60].reshape(-1, 3).mean(0).round().astype(int)
    print(os.path.basename(f), "corners", ["#%02x%02x%02x" % c for c in cm], "centre", "#%02x%02x%02x" % tuple(centre),
          "mean %.1f" % a.mean(), "bright%% %.2f" % (100 * (a.mean(2) > 200).mean()), "max chroma %d p99 chroma %d" % (sat.max(), np.percentile(sat, 99)))
print("== motion: mean abs diff between consecutive 0.5s frames; seconds with big change")
for n in (1, 2, 3):
    fs = sorted(glob.glob(f"{R}/frames/v{n}/2fps/*.jpg"))
    prev, diffs = None, []
    for f in fs:
        a = np.asarray(Image.open(f).convert("L").resize((240, 135))).astype(float)
        if prev is not None: diffs.append(np.abs(a - prev).mean())
        prev = a
    d = np.array(diffs)
    big = [round((i + 1) / 2, 1) for i, x in enumerate(d) if x > np.percentile(d, 80)]
    still = (d < 0.5).mean() * 100
    print(f"v{n}: mean {d.mean():.2f} median {np.median(d):.2f}  %%still(<0.5) {still:.0f}%  top-20%% change at s: {big}")
