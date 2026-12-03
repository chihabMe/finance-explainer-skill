"""Free local voice (stand-in for ElevenLabs until SOUND_KEY exists): Kokoro TTS with word times from the model's
own phoneme durations.
usage: python -I kokoro_tts.py VOICE TEXTFILE OUT_BASE [speed] [sentence_pause]
Writes OUT_BASE.mp3 and OUT_BASE.words.json ([{w, t0, t1}], one entry per whitespace word of the script, the same
shape tts_ts.py writes, so build.py's T(i) works unchanged)."""
import json, re, subprocess, sys, wave

DEPS = "C:/Users/TCHSPACR/Documents/Codex/2026-12-01/fin/work/quiet-leak-full"
sys.path.insert(0, DEPS + "/python-deps")
import numpy as np
from kokoro_onnx import Kokoro

voice, textfile, out = sys.argv[1], sys.argv[2], sys.argv[3]
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
spause = float(sys.argv[5]) if len(sys.argv) > 5 else 0.32
text = open(textfile, encoding="utf-8").read().strip()
words = text.split()
k = Kokoro(DEPS + "/voice/model.onnx", DEPS + "/voice/voices.bin")

# one sentence at a time: each sentence's phoneme groups (split on spaces) map 1:1 onto its words
sentences = re.findall(r"[^.!?]+[.!?]", text)
audio_parts, times, offset, sr = [], [], 0.0, 24000
for s in sentences:
    sw = s.split()
    say = s.replace("-", " ")                              # "twenty-four" is spoken as two words
    a, sr, sp = k.create_timed(say, voice=voice, speed=speed, lang="en-us", sentence_pause=0.0, clause_pause=0.12)
    groups, cur = [], []
    for t in sp:
        if t.phoneme == " ":
            if cur: groups.append(cur); cur = []
        elif re.search(r"\w", t.phoneme) or (cur and t.phoneme not in ",.!?;:"):
            cur.append(t)
    if cur: groups.append(cur)
    # the phonemizer sometimes merges short words ("for the" -> one group): split merged groups by each word's own
    # phoneme length, so every spoken word (hyphen pieces counted separately) gets its own span
    spoken = [p for w in sw for p in w.split("-")]
    plen = [max(1, len(re.sub(r"[ˈˌ.,!?;:\s]", "", k.tokenizer.phonemize(re.sub(r"[^\w']", "", p), "en-us")))) for p in spoken]
    spans, wi = [], 0
    for gi_, g in enumerate(groups):
        left_g = len(groups) - gi_ - 1
        glen = len(g); best, acc, n = 1, 0, 0
        for n in range(1, len(spoken) - wi - left_g + 1):
            acc = sum(plen[wi:wi + n])
            if abs(acc - glen) < abs(sum(plen[wi:wi + best]) - glen): best = n
        if gi_ == len(groups) - 1: best = len(spoken) - wi
        best = min(best, len(spoken) - wi)
        if best <= 0:                                       # more phoneme groups than words ("1999" is spoken as
            if spans: spans[-1][1] = g[-1].end              # several words): fold the extra group into the last word
            continue
        cut = np.cumsum([0] + plen[wi:wi + best]) / max(1, sum(plen[wi:wi + best]))
        for j in range(best):
            a_i = min(len(g) - 1, int(round(cut[j] * len(g)))); b_i = max(a_i, min(len(g) - 1, int(round(cut[j + 1] * len(g))) - 1))
            spans.append([g[a_i].start, g[b_i].end])
        wi += best
    if len(spans) != len(spoken):
        print(f"WARN spans {len(spans)} != words {len(spoken)} in: {s.strip()[:60]}")
    nz = np.flatnonzero(np.abs(a) > 0.008)
    lead = nz[0] / sr if len(nz) else 0.0
    a = a[int(max(0, nz[0] - 0.005 * sr)): nz[-1] + int(0.04 * sr)]
    shift = offset - max(0.0, lead - 0.005)
    si = 0
    for w in sw:
        p = len(w.split("-")); g = spans[si:si + p] or spans[-1:]
        si += p
        times.append([g[0][0] + shift, g[-1][1] + shift])
    gap = spause if s.rstrip()[-1] in ".!?" else 0.12
    audio_parts += [a, np.zeros(int(gap * sr), dtype=a.dtype)]
    offset += len(a) / sr + gap
audio = np.concatenate(audio_parts[:-1])
times[0][0] = 0.0
for i in range(1, len(times)):                              # keep times monotonic
    times[i][0] = max(times[i][0], times[i - 1][0] + 0.02)

wav = out + ".wav"
with wave.open(wav, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ar", "44100", "-b:a", "192k", out + ".mp3"], check=True)
res = [{"w": w, "t0": round(t[0], 3), "t1": round(t[1], 3)} for w, t in zip(words, times)]
json.dump(res, open(out + ".words.json", "w"), indent=0)
dur = len(audio) / sr
gaps = [res[i + 1]["t0"] - res[i]["t1"] for i in range(len(res) - 1)]
print(f"{voice} x{speed}: {dur:.2f}s, {len(words)} words, {len(words) / dur:.2f} w/s, "
      f"pauses>0.4s: {sum(g > 0.4 for g in gaps)}, longest {max(gaps):.2f}s, last word ends {res[-1]['t1']:.2f}s")
