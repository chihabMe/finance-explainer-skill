"""Rank candidate voices by how close they sound to a reference narrator (speaker-embedding cosine similarity).

usage: ~/.venvs/voiceid/bin/python -I voice_rank.py OUT.json VOICES_JSON REF.wav [REF.wav ...] -- CANDIDATE_DIR [CANDIDATE_DIR ...]
REF files are isolated vocal stems of the reference narrator; their embeddings are averaged into one target.
Candidates are *.mp3 previews named <voice_id>.mp3; VOICES_JSON files (comma-separated) give names/metadata.
This only ranks library voices to choose from; it does not clone anyone.
"""
import glob, json, sys
import numpy as np
from resemblyzer import VoiceEncoder, preprocess_wav

out, vjson = sys.argv[1], sys.argv[2]
rest = sys.argv[3:]
cut = rest.index("--")
refs, dirs = rest[:cut], rest[cut + 1:]
meta = {}
for p in vjson.split(","):
    try: meta.update(json.load(open(p)))
    except FileNotFoundError: pass
enc = VoiceEncoder("cpu")
target = np.mean([enc.embed_utterance(preprocess_wav(r)) for r in refs], axis=0)
target /= np.linalg.norm(target)
rows = []
for d in dirs:
    for f in sorted(glob.glob(d + "/*.mp3")):
        try:
            e = enc.embed_utterance(preprocess_wav(f))
        except Exception as ex:
            continue
        vid = f.rsplit("/", 1)[1][:-4]
        m = meta.get(vid, {})
        rows.append({"score": round(float(np.dot(e, target) / np.linalg.norm(e)), 4), "voice_id": vid, "name": m.get("name"),
                     "accent": m.get("accent"), "use_case": m.get("use_case"), "descriptive": m.get("descriptive"),
                     "cloned_by_count": m.get("cloned_by_count"), "free_users_allowed": m.get("free_users_allowed"), "file": f})
rows.sort(key=lambda r: -r["score"])
json.dump(rows, open(out, "w"), indent=1)
for r in rows[:25]:
    print(r["score"], r["name"], r["accent"], r["use_case"], r["descriptive"], r["cloned_by_count"], r["voice_id"])
