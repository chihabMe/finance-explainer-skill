"""Motion density of a video: mean abs frame difference between frames STEP seconds apart.
usage: python3 -I motion_stats.py VIDEO [STEP=0.25]   (prints overall numbers and every still stretch >= 0.75 s)"""
import subprocess, sys
import numpy as np
v = sys.argv[1]; step = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
w, h = 240, 136
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", f"fps={1/step},scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
still = d < 0.35
print(f"{v.rsplit('/',1)[-1]}: mean diff {d.mean():.2f}, median {np.median(d):.2f}, still steps {100*still.mean():.0f}%")
run = 0
for i, s in enumerate(list(still) + [False]):
    if s: run += 1
    else:
        if run * step >= 0.75: print(f"  still {((i-run)*step):6.2f}-{(i*step):6.2f}s ({run*step:.2f}s)")
        run = 0
