"""Build an episode (ep02 "The Hardest Worker" is the template): src/scenes/*.html + src/scenes.json + src/sfx.json + src/words.json -> compositions/ + index.html.

Scenes are written with macros that expand to the kit's SVG (kit/src/defs.svg.html, kit/src/kit.js):
  <!--@pawn id=.. x=.. y=.. kind=hero|grey|crowd s=1 arms=none|cheer|point|hold|down-->
  <!--@pill id=.. x=.. y=.. text=".." [text2=".."] [kind=dark] [size=30]-->  texts: <id>-a, <id>-b (for K.swapPill)
  <!--@label id=.. x=.. y=.. text=".." [size=28] [color=#9a9a9a] [weight=700] [anchor=middle]-->
  <!--@money id=.. x=.. y=.. text="$0" [size=128]-->
  <!--@icon id=.. name=lucide-name x=.. y=.. size=92 [color=#fff] [glow=1]-->   (x,y = centre)
  <!--@spot x=.. y=floorY [w=1]-->            spotlight beam + pool + dashed ring
  <!--@floor x1=.. x2=.. y=.. [dash=0]-->
  <!--@card id=.. x=.. y=.. w=.. h=.. [title=".."]--> ... <!--@/card-->   (children use card-local coordinates)
  <!--@jar id=.. x=.. y=.. [s=1]-->            glass jar outline, base at (x,y); its coin layer id = <id>-coins
  <!--@ring id=.. x=.. y=.. [r=60]-->           ripple ring for K.ring at an impact
Life layer added automatically: idle breathing/sway on every pawn (<id>-idle), turning ring + breathing beam on every
spot, dust motes (#<scene>-motes), and a punch wrapper (PUNCH) for K.punch. Icons, cards and jars can K.draw.
  <!--@world--> ... <!--@/world-->            the camera world (dot grid inside) + bokeh + vignette + grain around it
In scene JS: T(i[, d]) = scene-local time of spoken word i (+d); CAM / BLUR = this scene's camera and whip blur;
DUR = scene length; background bokeh group = #<scene>-bk. Icons used anywhere are collected automatically.
Frame size: "format": {"w":1080,"h":1920,"ts":1.45} in src/scenes.json makes a 9:16 build (default 1920x1080, ts 1.35).
usage: python -I build.py"""
import builtins, functools, json, os, random, re, shlex, zlib
open = functools.partial(builtins.open, encoding="utf-8")   # Windows: never the ANSI codepage

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(HERE, "../../../kit"))
DEFS = re.sub(r"<!--.*?-->", "", open(os.path.join(KIT, "src/defs.svg.html")).read(), flags=re.S)
JS = open(os.path.join(KIT, "src/kit.js")).read()
ICONS = os.path.join(KIT, "node_modules/lucide-static/icons")
WORDS = json.load(open(os.path.join(HERE, "src/words.json")))
W = [round(w["t0"], 3) for w in WORDS]
SC = json.load(open(os.path.join(HERE, "src/scenes.json")))
LIFE = {"pawns": [], "spots": []}
FMT = SC.get("format", {"w": 1920, "h": 1080, "ts": 1.35})   # frame size; {"w":1080,"h":1920} = vertical
FW, FH = FMT["w"], FMT["h"]
TS = FMT.get("ts", 1.35)   # text scale: labels and pills read on a phone, where a 16:9 frame is ~1/3 of its width
END = SC["end"]

BODY = "M-42 0 L-42 -56 A42 42 0 0 1 42 -56 L42 0 Z"
ARMS = {
    "none": "",
    "cheer": '<g transform="translate(36 -64) rotate(-40)"><rect x="0" y="-7" width="52" height="14" rx="7"/></g>'
             '<g transform="translate(-36 -64) rotate(220)"><rect x="0" y="-7" width="52" height="14" rx="7"/></g>',
    "point": '<g transform="translate(36 -64) rotate(-10)"><rect x="0" y="-7" width="60" height="14" rx="7"/></g>',
    "hold": '<g transform="translate(34 -60) rotate(20)"><rect x="0" y="-7" width="50" height="14" rx="7"/></g>',
    "down": '<g transform="translate(34 -56) rotate(70)"><rect x="0" y="-7" width="46" height="14" rx="7"/></g>',
}


def kv(s):
    out = {}
    for tok in shlex.split(s):
        k, _, v = tok.partition("=")
        out[k] = v
    return out


PROPS = {   # identity comes from one prop (STYLE_BIBLE §3); drawn in the pawn's own fill, inside its idle group
    "chef": '<g id="{id}-prop"><rect x="-24" y="-176" width="48" height="16" rx="3"/><circle cx="-16" cy="-184" r="14"/>'
            '<circle cx="0" cy="-192" r="16"/><circle cx="16" cy="-184" r="14"/></g>',
    "sweat": '<g id="{id}-prop"><path d="M40 -150 q7 11 0 15 q-7 -4 0 -15Z"/><path d="M-44 -140 q6 10 0 13 q-6 -3 0 -13Z"/></g>',
}


def m_pawn(a):
    kind = a.get("kind", "hero"); s = a.get("s", "1")
    fill = {"hero": "#fff", "grey": "#8c8c8c", "crowd": "#6f6f6f"}[kind]
    glow = ' filter="url(#KP_glow-s)"' if kind == "hero" else ""
    arm = a.get("arms", "none")
    arm_g = f'<g id="{a["id"]}-arm">{ARMS[arm]}</g>' if arm != "none" else ""
    prop = PROPS[a["prop"]].replace("{id}", a["id"]) if a.get("prop") else ""
    LIFE["pawns"].append((a["id"], kind))
    return (f'<g transform="translate({a["x"]} {a["y"]}) scale({s})"><g id="{a["id"]}-idle"><g id="{a["id"]}" fill="{fill}"{glow}>'
            f'<path d="{BODY}"/><circle cx="0" cy="-131" r="29"/>{arm_g}{prop}</g></g></g>')


def m_pill(a):
    size = float(a.get("size", 30)) * TS; h = round(size * 1.87)
    if a.get("kind") == "dark":
        rect = f'<rect height="{h}" fill="#0b0b0b" stroke="#bdbdbd" stroke-width="2"/>'; col = "#e6e6e6"
    else:
        rect = f'<rect height="{h}" fill="#fff" filter="url(#KP_glow-s)"/>'; col = "#000"
    tx = lambda tid, t, op: (f'<text id="{tid}" y="{round(size * 0.37)}" text-anchor="middle" font-size="{size:g}" font-weight="700" '
                             f'letter-spacing="{size * 0.15:.1f}" fill="{col}"{op}>{t}</text>')
    second = tx(a["id"] + "-b", a["text2"], ' opacity="0"') if a.get("text2") else ""
    return (f'<g transform="translate({a["x"]} {a["y"]})"><g id="{a["id"]}" class="pill">{rect}'
            f'{tx(a["id"] + "-a", a["text"], "")}{second}</g></g>')


def m_label(a):
    size = float(a.get("size", 28)) * TS
    return (f'<text id="{a["id"]}" x="{a["x"]}" y="{a["y"]}" text-anchor="{a.get("anchor", "middle")}" font-size="{size:g}" '
            f'font-weight="{a.get("weight", 700)}" letter-spacing="{size * 0.16:.1f}" fill="{a.get("color", "#9a9a9a")}">{a["text"]}</text>')


def m_money(a):
    return (f'<text id="{a["id"]}" x="{a["x"]}" y="{a["y"]}" text-anchor="middle" font-size="{a.get("size", 128)}" '
            f'font-weight="900" letter-spacing="-2" fill="#fff" filter="url(#KP_glow-m)" '
            f'style="font-variant-numeric: tabular-nums">{a.get("text", "$0")}</text>')


def m_icon(a, used):
    used.add(a["name"]); size = float(a.get("size", 92)); col = a.get("color", "#fff")
    glow = ' filter="url(#KP_glow-s)"' if a.get("glow", "1" if col == "#fff" else "0") == "1" else ""
    sw = 2.4 * 24 / size
    return (f'<g transform="translate({float(a["x"]) - size / 2:g} {float(a["y"]) - size / 2:g})"><g id="{a["id"]}">'
            f'<use href="#KP_ic-{a["name"]}" width="{size:g}" height="{size:g}" stroke="{col}" stroke-width="{sw:.3f}"{glow}/></g></g>')


def m_spot(a):
    x = float(a["x"]); y = float(a["y"]); w = float(a.get("w", 1))
    sid = a.get("id") or f"KP_spot{len(LIFE['spots'])}"
    LIFE["spots"].append(sid)
    return (f'<g id="{sid}" class="spot"><polygon id="{sid}-beam" points="{x - 32 * w:g},-60 {x + 32 * w:g},-60 {x + 140 * w:g},{y:g} {x - 140 * w:g},{y:g}" '
            f'fill="url(#KP_beam)" filter="url(#KP_soft)"/><ellipse cx="{x:g}" cy="{y:g}" rx="{190 * w:g}" ry="36" fill="url(#KP_pool)"/>'
            f'<ellipse id="{sid}-ring" cx="{x:g}" cy="{y + 2:g}" rx="{96 * w:g}" ry="19" fill="none" stroke="#fff" stroke-opacity="0.6" '
            f'stroke-width="2" stroke-dasharray="9 8"/></g>')


def m_ring(a):
    return (f'<circle id="{a["id"]}" class="ring" cx="{a["x"]}" cy="{a["y"]}" r="{a.get("r", 60)}" fill="none" stroke="#fff" '
            f'stroke-width="{a.get("w", 3)}" opacity="0" filter="url(#KP_glow-s)"/>')


def m_floor(a):
    dash = ' stroke-dasharray="10 9"' if a.get("dash", "0") == "1" else ""
    return f'<line x1="{a["x1"]}" y1="{a["y"]}" x2="{a["x2"]}" y2="{a["y"]}" stroke="#4d4d4d" stroke-width="2"{dash}/>'


def m_card(a):
    w = float(a["w"]); h = float(a["h"])
    t = (f'<text y="{-h / 2 + 52:g}" text-anchor="middle" font-size="24" font-weight="700" letter-spacing="4.5" '
         f'fill="#8f8f8f">{a["title"]}</text>') if a.get("title") else ""
    return (f'<g transform="translate({a["x"]} {a["y"]})"><g id="{a["id"]}"><rect x="{-w / 2:g}" y="{-h / 2:g}" width="{w:g}" '
            f'height="{h:g}" rx="24" fill="#0e0e0e" stroke="#d0d0d0" stroke-width="2" pathLength="1"/>{t}')


def m_jar(a):
    s = a.get("s", "1")
    return (f'<g transform="translate({a["x"]} {a["y"]}) scale({s})"><g id="{a["id"]}">'
            f'<g id="{a["id"]}-coins"></g>'
            f'<path d="M-95 -250 L-95 -18 Q-95 0 -77 0 L77 0 Q95 0 95 -18 L95 -250 Q95 -268 77 -272 L-77 -272 Q-95 -268 -95 -250 Z" '
            f'fill="#ffffff" fill-opacity="0.03" stroke="#e8e8e8" stroke-width="3" filter="url(#KP_glow-s)" pathLength="1"/>'
            f'<rect x="-78" y="-300" width="156" height="30" rx="8" fill="#0e0e0e" stroke="#e8e8e8" stroke-width="3" pathLength="1"/>'
            f'<path d="M-72 -230 L-72 -40" stroke="#fff" stroke-opacity="0.18" stroke-width="10" stroke-linecap="round" pathLength="1"/></g></g>')


WORLD_OPEN = (f'<g id="KP_bk" filter="url(#KP_bokeh)">'
              f'<circle cx="{260*FW//1920}" cy="{250*FH//1080}" r="150" fill="#fff" opacity="0.06"/><circle cx="{1650*FW//1920}" cy="{210*FH//1080}" r="190" fill="#fff" opacity="0.055"/>'
              f'<circle cx="{1500*FW//1920}" cy="{880*FH//1080}" r="130" fill="#fff" opacity="0.05"/><circle cx="{420*FW//1920}" cy="{900*FH//1080}" r="210" fill="#fff" opacity="0.045"/>'
              f'<circle cx="{980*FW//1920}" cy="{120*FH//1080}" r="110" fill="#fff" opacity="0.04"/></g>'
              '<g filter="url(#KP_whip)"><g id="KP_punch"><g id="KP_cam"><rect x="-3000" y="-2000" width="9000" height="5000" fill="url(#KP_dots)"/>')
WORLD_CLOSE = (f'</g></g></g>__MOTES__<rect width="{FW}" height="{FH}" fill="url(#KP_vignette)" pointer-events="none"/>'
               f'<rect width="{FW}" height="{FH}" filter="url(#KP_grain)" opacity="0.05" pointer-events="none"/>')


def expand(src, used):
    def rep(m):
        name, rest = m.group(1), m.group(2) or ""
        if name == "/card": return "</g></g>"
        if name == "world": return WORLD_OPEN
        if name == "/world": return WORLD_CLOSE
        a = kv(rest)
        if name == "icon": return m_icon(a, used)
        return {"pawn": m_pawn, "pill": m_pill, "label": m_label, "money": m_money, "spot": m_spot, "floor": m_floor,
                "card": m_card, "jar": m_jar, "ring": m_ring}[name](a)
    return re.sub(r"<!--@(/?[a-z]+)\s*(.*?)-->", rep, src, flags=re.S)


def icon_symbol(name):
    s = open(os.path.join(ICONS, name + ".svg")).read()
    inner = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")].strip()
    inner = re.sub(r"<(path|circle|rect|line|polyline|polygon|ellipse)\b", r'<\1 pathLength="1"', inner)   # drawable (K.draw)
    return f'<symbol id="KP_ic-{name}" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" overflow="visible">{inner}</symbol>'


def resolve(expr):
    """'w:74' -> start of word 74; 'w:74+0.1'; 't:4.3'; plain number."""
    if isinstance(expr, (int, float)): return float(expr)
    m = re.fullmatch(r"(w|t):(\d+(?:\.\d+)?)([+-]\d+(?:\.\d+)?)?", expr)
    base = W[int(m.group(2))] if m.group(1) == "w" else float(m.group(2))
    return round(base + float(m.group(3) or 0), 3)


scenes = SC["scenes"]
starts = [resolve(s["start"]) for s in scenes]
ends = starts[1:] + [END]
hosts = []
os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
for sc, t0, t1 in zip(scenes, starts, ends):
    sid, prefix = sc["id"], sc["id"] + "-"
    path = os.path.join(HERE, "src/scenes", sid + ".html")
    if not os.path.exists(path):
        print(f"skip  {sid:>4}: no source yet"); continue
    src = open(path).read()
    used = set()
    LIFE["pawns"], LIFE["spots"] = [], []
    body = expand(src, used)
    rng = random.Random(sid)
    motes = "".join(f'<circle cx="{rng.uniform(40, FW - 40):.0f}" cy="{rng.uniform(120, FH + 120):.0f}" r="{rng.uniform(1.2, 3.2):.1f}" fill="#fff"/>'
                    for _ in range(46))
    body = body.replace("__MOTES__", f'<g id="KP_motes" opacity="0.85" filter="url(#KP_glow-s)">{motes}</g>')
    life = ["K.motes(tl,'#KP_motes',DUR,%d);" % (zlib.crc32(sid.encode()) % 997 + 3)]
    for k, (pid, kind) in enumerate(LIFE["pawns"]):
        amp = {"hero": 0.03, "grey": 0.022, "crowd": 0.018}[kind]
        life.append(f"K.idle(tl,'#{pid}-idle',DUR,{{amp:{amp},period:{1.55 + 0.17 * (k % 4):.2f},phase:{0.21 * (k % 5):.2f}}});")
    for sp in LIFE["spots"]:
        life.append(f"K.spotLife(tl,'#{sp}',DUR);")
    for extra in re.findall(r"/\* @icon ([^*]+)\*/", src):   # icons referenced by raw <use href="#KP_ic-..">
        used.update(extra.split())
    head = (f'<template><style>#root{{position:absolute;inset:0;overflow:hidden;background:#080808}}#root svg{{position:absolute;left:0;top:0}}'
            f'#root text{{font-family:Inter,sans-serif}}</style>'
            f'<div id="root" data-composition-id="{sid}" data-width="{FW}" data-height="{FH}" data-layout-allow-overflow data-layout-allow-overlap>'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FW} {FH}" width="{FW}" height="{FH}" data-layout-ignore>'
            f'{DEFS}<defs>{"".join(icon_symbol(n) for n in sorted(used))}</defs><rect width="{FW}" height="{FH}" fill="#080808"/>')
    svg_part, script_part = body.split("<script>", 1)
    script_part = script_part.rsplit("</script>", 1)[0]
    js = (f"<script>window.KDIM={{w:{FW},h:{FH}}};{JS}\n(function(){{var W={json.dumps(W)};var S0={t0};var DUR={round(t1 - t0, 3)};"
          f"function T(i,d){{return Math.max(0,W[i]-S0+(d||0));}}var CAM='#{prefix}cam',BLUR='#{prefix}whip-b',PUNCH='#{prefix}punch';"
          f"document.querySelectorAll('#root .pill').forEach(function(p){{K.pillFit(p);}});"
          f"var tl=gsap.timeline({{paused:true}});\n{''.join(life)}\n{script_part}\nwindow.__timelines['{sid}']=tl;}})();</script></template>")
    html = (head + svg_part + "</svg></div>" + js).replace("KP_", prefix)
    open(os.path.join(HERE, "compositions", sid + ".html"), "w").write(html)
    hosts.append(f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                 f'data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="1" data-track-kind="graphics" '
                 f'data-width="{FW}" data-height="{FH}"></div>')
    print(f"built {sid:>4}: {t0:6.2f} - {t1:6.2f}  icons: {' '.join(sorted(used))}")

# audio: voice, music bed, sound effects
SFX = json.load(open(os.path.join(HERE, "src/sfx.json")))
lens = {}
for f in os.listdir(os.path.join(HERE, "assets/audio/sfx")):
    if f.endswith(".mp3"):
        import subprocess
        lens[f[:-4]] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                             os.path.join(HERE, "assets/audio/sfx", f)], capture_output=True, text=True).stdout)
audio = [f'      <audio id="vo" src="assets/audio/vo.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>',
         f'      <audio id="music" src="assets/audio/music_bed.mp3" data-start="0" data-duration="{END}" data-track-index="11" '
         f'data-volume="{SC.get("music_volume", 0.32)}" data-fade-out="1.2"></audio>']
lanes = [0.0] * 10
for n, (name, at, vol) in enumerate(sorted(((s[0], resolve(s[1]), s[2] if len(s) > 2 else 0.5) for s in SFX["cues"]), key=lambda x: x[1])):
    d = min(lens[name], END - at)
    lane = next((i for i, free in enumerate(lanes) if free <= at), 0); lanes[lane] = at + d
    audio.append(f'      <audio id="sfx{n:03d}" src="assets/audio/sfx/{name}.mp3" data-start="{at}" data-duration="{d:.3f}" '
                 f'data-track-index="{20 + lane}" data-volume="{vol}"></audio>')

index = f'''<!doctype html>
<html lang="en" data-resolution="{'portrait' if FH > FW else 'landscape'}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={FW}, height={FH}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ margin: 0; width: {FW}px; height: {FH}px; overflow: hidden; background: #080808; }}</style>
  </head>
  <body>
    <!-- GENERATED by build.py from src/: edit src/, then run python3 -I build.py -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{FW}" data-height="{FH}">
{chr(10).join(hosts)}
{chr(10).join(audio)}
    </div>
    <script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{ paused: true }});</script>
  </body>
</html>
'''
open(os.path.join(HERE, "index.html"), "w").write(index)
print(f"index.html: {len(hosts)} scenes, {len(audio) - 2} sound effects, {END}s")
