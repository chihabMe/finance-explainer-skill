"""Generate sound effects with the ElevenLabs Sound Effects API (key SOUND_KEY in ~/.env, never printed).
usage: python3 -I el_sfx.py OUT_DIR specs.json      specs: {"name": ["prompt", seconds], ...}
Skips names that already exist. Writes OUT_DIR/<name>.mp3."""
import json, os, sys, urllib.request, urllib.error
k = next(l.split("=", 1)[1].strip().strip("\"'") for l in open("/home/user/.env") if l.startswith("SOUND_KEY="))
out, specs = sys.argv[1], json.load(open(sys.argv[2]))
os.makedirs(out, exist_ok=True)
for name, (prompt, secs) in specs.items():
    dst = os.path.join(out, name + ".mp3")
    if os.path.exists(dst): continue
    body = {"text": prompt, "duration_seconds": secs, "prompt_influence": 0.6}
    req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation", data=json.dumps(body).encode(),
                                 headers={"xi-api-key": k, "Content-Type": "application/json"}, method="POST")
    try:
        open(dst, "wb").write(urllib.request.urlopen(req, timeout=120).read()); print("ok", name)
    except urllib.error.HTTPError as e:
        print("FAIL", name, e.code, e.read()[:200])
