"""Make a 1080x1920 TikTok cover in the channel style from a JSON spec.
usage: python -I make_thumbnail.py spec.json

A cover that hooks = a short question or claim (2-4 words a line, huge), a big counter-intuitive NUMBER contrast, and a
pill that opens a curiosity gap. Two layouts:

"vs" (default when "rows" is given): two stacked rows, each a crop of a video frame + a label + a big number.
  The loser row is dimmed grey ("dim_image": false keeps its picture bright), the winner row glows. Best for paradox hooks (shiny car $900 vs old car $416,700).
"single": one frame crop under the headline (when there is no contrast to show).

Spec (paths are relative to the spec file):
{
  "video": "the-oldest-car.mp4", "out": "thumbnail.png",
  "headline": ["WHO'S", "RICHER?"],
  "pill": "IT'S NOT WHO YOU THINK",
  "rows": [ {"time": 3.85, "crop": [60, 430, 700, 490], "label": "NET WORTH", "big": "$900", "dim": true, "dim_image": false},
            {"time": 3.85, "crop": [1230, 430, 700, 490], "label": "NET WORTH", "big": "$416,700"} ],
  "vs": true
}
single: replace "rows" with "frame": {"time": 2.0, "crop": [x, y, w, h]}.
Everything important stays inside y 240..1680 (TikTok's profile grid shows covers cropped to 3:4).
Needs ffmpeg and Pillow. Fonts: Segoe UI Black, else Arial Black."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, BG = 1080, 1920, (8, 8, 8)
FONTS = [r"C:\Windows\Fonts\seguibl.ttf", r"C:\Windows\Fonts\ariblk.ttf"]
GREY, WHITE = (120, 120, 120, 255), (255, 255, 255, 255)


def font(size):
    for f in FONTS:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def tw(f, s, track): return sum(f.getlength(ch) for ch in s) + track * (len(s) - 1)


def fit(s, maxw, start, track, lo=28):
    size = start
    while size > lo and tw(font(size), s, track) > maxw: size -= 2
    return font(size)


def text(d, x, y, s, f, fill, track, anchor="c"):
    """Draw tracked text; x is the centre (anchor c) or left edge (anchor l); y is the cap top."""
    w = tw(f, s, track); x0 = x - w / 2 if anchor == "c" else x
    y0 = y - f.getbbox("H")[1]
    for ch in s:
        d.text((x0, y0), ch, font=f, fill=fill); x0 += f.getlength(ch) + track
    return w


def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def glow(img, lay, r, k):
    g = lay.filter(ImageFilter.GaussianBlur(r)); a = g.getchannel("A").point(lambda v: min(255, int(v * k))); g.putalpha(a)
    img = Image.alpha_composite(img, g)
    return Image.alpha_composite(img, lay)


def grab(video, t, crop):
    tmp = os.path.join(tempfile.gettempdir(), f"thumb_{t:.2f}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", tmp], check=True)
    im = Image.open(tmp).convert("RGB")
    if crop: x, y, w, h = crop; im = im.crop((x, y, x + w, y + h))
    return im


def fade(im, edge):
    w, h = im.size; m = Image.new("L", (w, h), 255); d = ImageDraw.Draw(m)
    for i in range(edge): d.rectangle([i, i, w - 1 - i, h - 1 - i], outline=int(255 * (i / edge) ** 1.6))
    out = im.convert("RGBA"); out.putalpha(m); return out


def headline(img, lines, top):
    lines = [l.upper() for l in lines]; track = 4
    size = 184
    while size > 70 and max(tw(font(size), l, track) for l in lines) > 990: size -= 4
    f = font(size); lh = int(size * 1.02)
    lay = layer(); d = ImageDraw.Draw(lay)
    for k, l in enumerate(lines): text(d, W / 2, top + k * lh, l, f, WHITE, track)
    return glow(img, lay, 22, 0.9), top + len(lines) * lh - int(size * 0.28)


def pill(img, s, y):
    s = s.upper(); track = 3; f = fit(s, 900, 54, track)
    w = tw(f, s, track); ph = int(f.size * 1.9); pw = int(w + 96)
    lay = layer(); ImageDraw.Draw(lay).rounded_rectangle([(W - pw) // 2, y, (W + pw) // 2, y + ph], radius=ph // 2, fill=(245, 245, 245, 255))
    img = glow(img, lay, 30, 1.0)
    cap = f.getbbox("H"); text(ImageDraw.Draw(img), W / 2, y + (ph - (cap[3] - cap[1])) / 2, s, f, (8, 8, 8, 255), track)
    return img


def spotlight(img, cx, cy, rx, ry, a):
    lay = layer(); ImageDraw.Draw(lay).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 255, 255, a))
    return Image.alpha_composite(img, lay.filter(ImageFilter.GaussianBlur(90)))


def vs_rows(img, spec, base, y0):
    rows = spec["rows"]; rh = 380; gap = 60; iw = 600
    for k, r in enumerate(rows):
        y = y0 + k * (rh + gap); dim = r.get("dim", False)
        fr = grab(os.path.join(base, spec["video"]), r["time"], r.get("crop"))
        s = min(iw / fr.width, rh / fr.height); fr = fr.resize((int(fr.width * s), int(fr.height * s)), Image.LANCZOS)
        if dim and r.get("dim_image", True): fr = ImageEnhance.Brightness(ImageEnhance.Contrast(fr).enhance(0.8)).enhance(0.55)
        else: img = spotlight(img, 20 + iw // 2, y + rh // 2, 420, 260, 34)
        # card
        lay = layer(); ImageDraw.Draw(lay).rounded_rectangle([20, y - 10, W - 20, y + rh + 10], radius=28,
                                                             outline=(70, 70, 70, 255) if dim else (235, 235, 235, 255), width=3)
        img = glow(img, lay, 12, 0 if dim else 0.8)
        img.alpha_composite(fade(fr, 40), (20 + (iw - fr.width) // 2, y + (rh - fr.height) // 2))
        # label + big number, right column
        cx = 20 + iw + (W - 40 - iw) // 2; colw = W - 40 - iw - 30
        lay = layer(); d = ImageDraw.Draw(lay)
        lf = fit(r["label"].upper(), colw, 40, 4); text(d, cx, y + rh // 2 - 100, r["label"].upper(), lf, GREY if dim else (200, 200, 200, 255), 4)
        bf = fit(r["big"], colw, 120, 0); text(d, cx, y + rh // 2 - 30, r["big"], bf, (110, 110, 110, 255) if dim else WHITE, 0)
        img = glow(img, lay, 18, 0 if dim else 1.0)
    if spec.get("vs", True) and len(rows) == 2:
        cy = y0 + rh + gap // 2; lay = layer(); d = ImageDraw.Draw(lay)
        d.ellipse([W // 2 - 50, cy - 50, W // 2 + 50, cy + 50], fill=(8, 8, 8, 255), outline=(240, 240, 240, 255), width=4)
        text(d, W / 2, cy - 19, "VS", font(40), WHITE, 1)
        img = glow(img, lay, 10, 0.7)
    return img, y0 + len(rows) * rh + (len(rows) - 1) * gap


def single(img, spec, base, y0):
    fspec = spec["frame"]; fr = grab(os.path.join(base, spec["video"]), fspec["time"], fspec.get("crop"))
    s = min(W / fr.width, 760 / fr.height); fr = fr.resize((int(fr.width * s), int(fr.height * s)), Image.LANCZOS)
    img = spotlight(img, W // 2, y0 + fr.height // 2, 600, 400, 30)
    img.alpha_composite(fade(fr, 70), ((W - fr.width) // 2, y0)); return img, y0 + fr.height


def main():
    sp = sys.argv[1]; base = os.path.dirname(os.path.abspath(sp)); spec = json.load(open(sp, encoding="utf-8"))
    img = Image.new("RGBA", (W, H), BG + (255,))
    img, y = headline(img, spec["headline"], 250)
    img, y = (vs_rows if "rows" in spec else single)(img, spec, base, y + 60)
    img = pill(img, spec["pill"], min(y + 50, 1580))
    out = os.path.join(base, spec.get("out", "thumbnail.png")); img.convert("RGB").save(out); print(out)


if __name__ == "__main__":
    main()
