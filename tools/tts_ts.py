"""ElevenLabs TTS with word times (key SOUND_KEY in ~/.env, never printed).
usage: python3 -I tts_ts.py VOICE_NAME_OR_ID TEXTFILE OUT_BASE [speed] [stability] [style] [model]
A 20-character id is used as-is (works for Voice Library voices); otherwise the name is looked up in the account.
Writes OUT_BASE.mp3 and OUT_BASE.words.json ([{"w":word,"t0":s,"t1":s}])."""
import base64, json, re, sys, urllib.request, urllib.error
name, tf, out = sys.argv[1:4]
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
stab = float(sys.argv[5]) if len(sys.argv) > 5 else 0.4
style = float(sys.argv[6]) if len(sys.argv) > 6 else 0.35
k = next(l.split("=", 1)[1].strip().strip("\"'") for l in open(__import__("os").path.expanduser("~/.env"), encoding="utf-8") if l.startswith("SOUND_KEY="))
model = sys.argv[7] if len(sys.argv) > 7 else "eleven_multilingual_v2"
if re.fullmatch(r"[A-Za-z0-9]{20}", name):
    vid = name
else:
    vs = json.load(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": k}), timeout=30))["voices"]
    vid = next(v["voice_id"] for v in vs if re.split(r" [-–] ", v["name"])[0].strip().lower() == name.lower())
text = open(tf, encoding="utf-8").read().strip()
body = {"text": text, "model_id": model,
        "voice_settings": {"stability": stab, "similarity_boost": 0.8, "style": style, "use_speaker_boost": True, "speed": speed}}
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
                             data=json.dumps(body).encode(), headers={"xi-api-key": k, "Content-Type": "application/json"}, method="POST")
try:
    r = json.load(urllib.request.urlopen(req, timeout=120))
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read()[:400]!r}")
open(out + ".mp3", "wb").write(base64.b64decode(r["audio_base64"]))
a = r["alignment"]; ch, st, en = a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]
words, cur = [], None
for c, s, e in zip(ch, st, en):
    if c.isalnum() or c in "'$,%-" and cur:
        if cur is None: cur = {"w": "", "t0": s, "t1": e}
        cur["w"] += c; cur["t1"] = e
    elif cur:
        words.append(cur); cur = None
if cur: words.append(cur)
for w in words: w["w"] = w["w"].strip(",'-")
json.dump(words, open(out + ".words.json", "w"), indent=0)
print("wrote", out, len(words), "words, ends", round(words[-1]["t1"], 2), "s")
