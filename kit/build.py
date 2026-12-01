"""Assemble kit scenes: src/scenes/*.html -> compositions/*.html.
Placeholders in a scene source:
  <!--KIT:DEFS-->               shared filters, gradients, patterns, pawn symbol
  <!--KIT:ICONS wallet brain--> Lucide icons as <symbol id="KP_ic-NAME" viewBox="0 0 24 24">
  /*KIT:JS*/                    the motion helpers (K.*)
"KP_" becomes the scene's id prefix (data-kit-prefix on the first line, default '<scene>-'), so ids stay unique.
usage: python3 -I build.py"""
import glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
defs = open(os.path.join(HERE, "src/defs.svg.html")).read()
js = open(os.path.join(HERE, "src/kit.js")).read()
ICONS = os.path.join(HERE, "node_modules/lucide-static/icons")

def icon(name):
    s = open(os.path.join(ICONS, name + ".svg")).read()
    inner = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")].strip()
    return f'<symbol id="KP_ic-{name}" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" overflow="visible">{inner}</symbol>'

for src in sorted(glob.glob(os.path.join(HERE, "src/scenes/*.html"))):
    name = os.path.splitext(os.path.basename(src))[0]
    s = open(src).read()
    m = re.search(r'data-kit-prefix="([^"]+)"', s)
    prefix = m.group(1) if m else name + "-"
    s = s.replace("<!--KIT:DEFS-->", re.sub(r"<!--.*?-->", "", defs, flags=re.S))
    s = re.sub(r"<!--KIT:ICONS ([^>]*)-->", lambda mm: "<defs>" + "".join(icon(n) for n in mm.group(1).split()) + "</defs>", s)
    s = s.replace("/*KIT:JS*/", js)
    s = s.replace("KP_", prefix)
    out = os.path.join(HERE, "compositions", name + ".html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(s)
    print("built", os.path.relpath(out, HERE), len(s), "bytes")
