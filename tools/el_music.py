"""Compose an original instrumental bed with the ElevenLabs Music API (key SOUND_KEY, never printed).
usage: python3 -I el_music.py OUT.mp3 SECONDS "prompt" """
import json, sys, urllib.request, urllib.error
k = next(l.split("=", 1)[1].strip().strip("\"'") for l in open("/home/user/.env") if l.startswith("SOUND_KEY="))
out, secs, prompt = sys.argv[1], float(sys.argv[2]), sys.argv[3]
body = {"prompt": prompt, "music_length_ms": int(secs * 1000), "force_instrumental": True}
req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", data=json.dumps(body).encode(),
                             headers={"xi-api-key": k, "Content-Type": "application/json"}, method="POST")
try:
    open(out, "wb").write(urllib.request.urlopen(req, timeout=300).read()); print("ok", out)
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read()[:300]!r}")
