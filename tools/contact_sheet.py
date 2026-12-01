"""Make labelled contact sheets from a folder of frames.
usage: python3 -I contact_sheet.py FRAME_DIR OUT_PREFIX FPS_OF_FRAMES STEP COLS ROWS [T0]
Takes every STEP-th frame; labels each tile with its time in seconds (T0 + index/FPS)."""
import sys, glob
from PIL import Image, ImageDraw, ImageFont
d, out, fps, step, cols, rows = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
t0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
files = sorted(glob.glob(d + "/*.jpg"))
picked = [(i, f) for i, f in enumerate(files) if i % step == 0]
W, H = 320, 180
try: font = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", 22)
except Exception: font = ImageFont.load_default()
per = cols * rows
for s in range(0, len(picked), per):
    sheet = Image.new("RGB", (cols * W, rows * H), (40, 0, 0))
    dr = ImageDraw.Draw(sheet)
    for k, (i, f) in enumerate(picked[s:s + per]):
        im = Image.open(f).convert("RGB").resize((W, H))
        x, y = (k % cols) * W, (k // cols) * H
        sheet.paste(im, (x, y))
        t = t0 + i / fps
        dr.rectangle([x, y, x + 78, y + 26], fill=(200, 0, 0))
        dr.text((x + 4, y + 1), f"{t:.1f}s" if fps > 2 else f"{t:.0f}s", fill="white", font=font)
        dr.rectangle([x, y, x + W - 1, y + H - 1], outline=(200, 0, 0))
    name = f"{out}_{s // per + 1}.jpg"; sheet.save(name, quality=85); print(name, len(picked[s:s + per]))
