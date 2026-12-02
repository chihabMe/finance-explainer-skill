"""Original music bed via OpenRouter (Google Lyria 3, free preview). Key OPENROUTER_API_KEY in ~/.env, never printed.
usage: python -I or_music.py OUT_BASE "<prompt>" [model]
Writes OUT_BASE.<ext> (audio) and OUT_BASE.response.json (the reply with the audio data cut out)."""
import base64, json, os, sys, urllib.request

out, prompt = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "google/lyria-3-pro-preview"
key = next(l.split("=", 1)[1].strip().strip('"') for l in open(os.path.expanduser("~/.env"), encoding="utf-8")
           if l.startswith("OPENROUTER_API_KEY="))
body = {"model": model, "modalities": ["text", "audio"], "messages": [{"role": "user", "content": prompt}]}
req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                             headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
try:
    raw = urllib.request.urlopen(req, timeout=600).read()
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read()[:800].decode(errors="replace")); sys.exit(1)
r = json.loads(raw)
found = []
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if isinstance(v, str) and len(v) > 5000:
                data = v.split(",", 1)[1] if v.startswith("data:") else v
                fmt = (o.get("format") or (v[5:v.index(";")].split("/")[-1] if v.startswith("data:") else "mp3")).replace("mpeg", "mp3")
                fn = f"{out}.{len(found)}.{fmt}" if found else f"{out}.{fmt}"
                open(fn, "wb").write(base64.b64decode(data)); found.append(fn)
                o[k] = f"<{len(v)} chars saved to {fn}>"
            else:
                walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f"{path}[{i}]")
walk(r)
json.dump(r, open(out + ".response.json", "w"), indent=1)
print("saved:", found or "no audio found; see response.json")
