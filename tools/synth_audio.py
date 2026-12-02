"""Original sound, made from code (free stand-in for ElevenLabs Music / SFX).
usage: python -I synth_audio.py OUT_DIR SECONDS
Writes OUT_DIR/music_bed.mp3 (warm lo-fi: Rhodes-style FM chords, soft kick, rim, hats, sub bass, ~82 BPM)
and OUT_DIR/sfx/*.mp3 (pop, click-soft, tick, whoosh-short, ping, chime, thud, swell, sparkle, rise)."""
import os, subprocess, sys, wave
import numpy as np

SR = 44100
out_dir, LEN = sys.argv[1], float(sys.argv[2])
rng = np.random.default_rng(7)
os.makedirs(os.path.join(out_dir, "sfx"), exist_ok=True)


def save(x, path):
    x = x / max(1e-9, np.max(np.abs(x))) * 0.89
    if x.ndim == 1: x = np.stack([x, x], 1)
    wav = path[:-4] + ".wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", path], check=True)
    os.remove(wav)


def t_(d): return np.arange(int(d * SR)) / SR
def env(d, a, r, curve=4.0):
    t = t_(d); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-curve * np.maximum(0, t - a) / max(r, 1e-4)); return e
def lp(x, a):   # one-pole low-pass via exponential smoothing (vectorised with cumulative trick for short sounds)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y
def hz(n): return 440 * 2 ** ((n - 69) / 12)


# ---------- music bed ----------
BPM = 82; beat = 60 / BPM; bar = 4 * beat
N = int(LEN * SR) + SR
L = np.zeros(N); R = np.zeros(N)
def add(x, t, pan=0.0, g=1.0):
    i = int(t * SR); j = min(N, i + len(x))
    if i >= N: return
    L[i:j] += x[:j - i] * g * (1 - max(0, pan)); R[i:j] += x[:j - i] * g * (1 + min(0, pan))

def rhodes(f, d, vel=1.0):
    t = t_(d); idx = 1.6 * np.exp(-t * 3.0) * vel
    tone = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t)) + 0.18 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 5)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.6 * t)
    return tone * trem * env(d, 0.004, d * 0.9, 3.2) * vel

# Fmaj9 - Em7 - Dm9 - Cmaj7(add9): calm, unresolved, loops every 4 bars
CHORDS = [[53, 60, 64, 67, 69], [52, 59, 62, 67, 71], [50, 57, 60, 64, 69], [48, 55, 59, 64, 62]]
BASS = [41, 40, 38, 36]
kick_t = t_(0.5); kick = np.sin(2 * np.pi * (45 * kick_t + 70 * (1 - np.exp(-kick_t * 28)) / 28)) * env(0.5, 0.002, 0.32, 4.5)
rim = lp(rng.standard_normal(int(0.12 * SR)), 0.35) * env(0.12, 0.001, 0.05, 5) + 0.4 * np.sin(2 * np.pi * 1800 * t_(0.12)) * env(0.12, 0.001, 0.02, 5)
hat_n = np.diff(rng.standard_normal(int(0.06 * SR) + 1)); hat = hat_n * env(0.06, 0.001, 0.025, 5)

nbars = int(LEN / bar) + 2
for b in range(nbars):
    t0 = b * bar; ch = CHORDS[b % 4]
    intro = min(1.0, (b + 1) / 2)                    # first two bars a little softer
    for k, n in enumerate(ch):                        # chord on 1, light re-strike on the "and" of 3
        add(rhodes(hz(n), bar * 0.95, 0.55), t0 + k * 0.012, pan=(k - 2) * 0.15, g=0.16 * intro)
        add(rhodes(hz(n + 12 if k == 4 else n), beat * 1.4, 0.28), t0 + 2.5 * beat + k * 0.01, pan=(2 - k) * 0.12, g=0.07 * intro)
    bf = hz(BASS[b % 4])
    for s, d in ((0, 1.6), (1.75, 0.5), (2.5, 1.4)):  # round sub bass
        tb = t_(d * beat); add(np.sin(2 * np.pi * bf * tb) * env(d * beat, 0.01, d * beat, 2.0), t0 + s * beat, g=0.30 * intro)
    if b >= 1:
        for s in (0, 1.5, 2.0 + (0.5 if b % 2 else 0)):  # lazy kick pattern
            add(kick, t0 + s * beat, g=0.55)
        for s in (1, 3): add(rim, t0 + s * beat + 0.015, pan=0.1, g=0.20)
        for i8 in range(8):
            sw = 0.06 * beat if i8 % 2 else 0          # swing
            add(hat, t0 + i8 * beat / 2 + sw, pan=-0.25, g=0.10 if i8 % 2 else 0.14)
# vinyl texture
crackle = np.zeros(N); pos = rng.integers(0, N, int(LEN * 9)); crackle[pos] = rng.uniform(-1, 1, len(pos)) * 0.25
hiss = rng.standard_normal(N) * 0.004
L += crackle + hiss; R += np.roll(crackle, 37) + hiss
# small room: a few feed-forward taps
for d, g in ((0.031, 0.22), (0.047, 0.18), (0.071, 0.14), (0.113, 0.1)):
    s = int(d * SR); L[s:] += 0.6 * g * R[:-s]; R[s:] += 0.6 * g * L[:-s]
mix = np.stack([L, R], 1)[: int(LEN * SR)]
fade = int(2.0 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]; mix[: int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))[:, None]
save(mix, os.path.join(out_dir, "music_bed.mp3"))

# ---------- sound effects (quiet, crisp UI/foley, STYLE_BIBLE §7) ----------
S = {}
t = t_(0.09); S["pop"] = np.sin(2 * np.pi * (420 * t + 900 * (1 - np.exp(-t * 60)) / 60)) * env(0.09, 0.002, 0.05, 5)
S["click-soft"] = lp(rng.standard_normal(int(0.03 * SR)), 0.5) * env(0.03, 0.0005, 0.012, 5) + 0.5 * np.sin(2 * np.pi * 2400 * t_(0.03)) * env(0.03, 0.0005, 0.006, 5)
S["tick"] = np.sin(2 * np.pi * 3100 * t_(0.025)) * env(0.025, 0.0005, 0.008, 5) + 0.3 * np.diff(rng.standard_normal(int(0.025 * SR) + 1)) * env(0.025, 0.0005, 0.004, 5)
d = 0.42; t = t_(d); nz = rng.standard_normal(len(t)); cut = 0.04 + 0.5 * np.sin(np.pi * t / d) ** 2
w = np.empty_like(nz); acc = 0.0
for i in range(len(nz)): acc += cut[i] * (nz[i] - acc); w[i] = acc
S["whoosh-short"] = w * np.sin(np.pi * t / d) ** 2
t = t_(0.7); S["ping"] = (np.sin(2 * np.pi * 1568 * t) + 0.3 * np.sin(2 * np.pi * 3136 * t)) * env(0.7, 0.002, 0.5, 5)
t = t_(1.6); S["chime"] = sum(np.sin(2 * np.pi * hz(n) * t) * g for n, g in ((76, 1), (83, 0.7), (88, 0.5), (91, 0.3))) * env(1.6, 0.004, 1.4, 4)
t = t_(0.35); S["thud"] = np.sin(2 * np.pi * (55 * t + 60 * (1 - np.exp(-t * 35)) / 35)) * env(0.35, 0.002, 0.22, 5) + 0.3 * lp(rng.standard_normal(len(t)), 0.08) * env(0.35, 0.001, 0.05, 5)
t = t_(1.4); S["swell"] = sum(np.sin(2 * np.pi * hz(n) * t) for n in (60, 64, 67, 71, 74)) * (t / 1.4) ** 2 * np.exp(-np.maximum(0, t - 1.2) * 20)
t = t_(0.5); S["sparkle"] = sum(np.sin(2 * np.pi * f * t) * env(0.5, 0.001 + k * 0.04, 0.12, 5) * (np.arange(len(t)) > k * 0.04 * SR)
                                for k, f in enumerate((2093, 2637, 3136, 4186)))
t = t_(0.6); S["rise"] = np.sin(2 * np.pi * (300 * t + 900 * t * t / 1.2)) * (t / 0.6) * np.exp(-np.maximum(0, t - 0.5) * 40) * 0.6
t = t_(0.18); S["coin-soft"] = (np.sin(2 * np.pi * 2637 * t) + 0.6 * np.sin(2 * np.pi * 3951 * t) + 0.3 * np.sin(2 * np.pi * 5274 * t)) * env(0.18, 0.001, 0.12, 5)
for name, x in S.items():
    pad = np.zeros(int(0.01 * SR)); save(np.concatenate([x, pad]), os.path.join(out_dir, "sfx", name + ".mp3"))
print("music_bed.mp3 +", len(S), "sfx:", " ".join(S))
