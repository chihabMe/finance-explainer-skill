"""Original upbeat chill-pop music bed, made from code (~110 BPM: electric piano stabs, bouncing plucked bass, punchy kick,
clap on 2 and 4, 16th hats, a bell arpeggio every other phrase, light kick-pump on the keys and bass).
The reference style's beds are bright and grooving (108-115 BPM), not lo-fi; this is an original composition in that
lane, not a copy of any track.
usage: python -I synth_pop.py OUT.mp3 SECONDS [BPM]"""
import os, subprocess, sys, wave
import numpy as np

SR = 44100
out, LEN = sys.argv[1], float(sys.argv[2])
BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 110
rng = np.random.default_rng(11)
beat = 60 / BPM; bar = 4 * beat; s16 = beat / 4
N = int((LEN + 2) * SR)
L = np.zeros(N); R = np.zeros(N); PUMP = np.ones(N)


def t_(d): return np.arange(int(d * SR)) / SR
def env(d, a, r, curve=4.0):
    t = t_(d); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-curve * np.maximum(0, t - a) / max(r, 1e-4))
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def add(x, t, pan=0.0, g=1.0, buf=None):
    i = int(t * SR); j = min(N, i + len(x))
    if i >= N or j <= i: return
    l, r = (L, R) if buf is None else buf
    l[i:j] += x[:j - i] * g * (1 - max(0, pan)); r[i:j] += x[:j - i] * g * (1 + min(0, pan))
def onepole(x, a):   # vectorised-enough one-pole low-pass for short notes
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y


def epiano(f, d, vel=1.0):   # bright FM electric piano with a bell-ish attack
    t = t_(d); idx = 2.2 * np.exp(-t * 6) * vel + 0.3
    tone = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 2 * f * t)) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 14)
    return tone * env(d, 0.003, d * 0.7, 3.0) * vel
def pluck_bass(f, d):
    t = t_(d); saw = sum(np.sin(2 * np.pi * k * f * t) / k for k in range(1, 7))
    bright = sum(np.sin(2 * np.pi * k * f * t) / k * np.exp(-t * (18 + 6 * k)) for k in range(2, 7))
    return (0.55 * np.sin(2 * np.pi * f * t) + 0.25 * saw + 0.35 * bright) * env(d, 0.004, d * 0.8, 3.2)
def bell(f, d):
    t = t_(d); return (np.sin(2 * np.pi * f * t + 1.2 * np.exp(-t * 4) * np.sin(2 * np.pi * 3.5 * f * t))) * env(d, 0.002, d, 4.5)

kt = t_(0.42)
kick = np.sin(2 * np.pi * (48 * kt + 110 * (1 - np.exp(-kt * 32)) / 32)) * env(0.42, 0.001, 0.28, 4.2)
kick[: int(0.004 * SR)] += rng.standard_normal(int(0.004 * SR)) * 0.4
cn = rng.standard_normal(int(0.22 * SR)); clap = np.zeros_like(cn)
for o in (0, 0.009, 0.018):   # three quick bursts + a short tail = a hand clap
    s = int(o * SR); e = env(0.23, 0.0005, 0.012 if o < 0.018 else 0.09, 4)[: len(cn) - s]; clap[s:] += cn[s:] * e
clap = np.diff(onepole(clap, 0.55), prepend=0) * 2.2
hat_n = np.diff(rng.standard_normal(int(0.05 * SR) + 1)); hat = hat_n * env(0.05, 0.0005, 0.018, 5)
ohat_n = np.diff(rng.standard_normal(int(0.22 * SR) + 1)); ohat = ohat_n * env(0.22, 0.001, 0.14, 4)

# Dmaj7 - Aadd9/C# - F#m7 - Esus4/E : bright, hopeful, loops every 4 bars (A major)
CHORDS = [[62, 66, 69, 73], [61, 64, 69, 71], [61, 64, 66, 69], [59, 64, 69, 71]]
BASS = [38, 37, 42, 40]
ARP = [[74, 78, 81, 85, 81, 78], [73, 76, 81, 83, 81, 76], [73, 76, 78, 81, 78, 76], [71, 76, 81, 83, 81, 76]]
STAB = (0, 1.5, 2.5, 3.5)            # e-piano rhythm, in beats: 1, and-of-2, and-of-3, and-of-4
BASSRIFF = ((0, 0, 0.45), (0.75, 12, 0.22), (1.5, 0, 0.4), (2.25, 12, 0.22), (2.5, 7, 0.4), (3.25, 0, 0.22), (3.5, 12, 0.4))
nbars = int(LEN / bar) + 2
keys = (np.zeros(N), np.zeros(N)); low = (np.zeros(N), np.zeros(N))
for b in range(nbars):
    t0 = b * bar; ch = CHORDS[b % 4]; full = b >= 2
    for s in STAB:
        dur = beat * (0.9 if s == 0 else 0.55)
        for k, n in enumerate(ch):
            add(epiano(hz(n), dur, 0.8 if s == 0 else 0.6), t0 + s * beat + k * 0.006, pan=(k - 1.5) * 0.18, g=0.11, buf=keys)
    if full:
        for s, iv, d in BASSRIFF:
            add(pluck_bass(hz(BASS[b % 4] + iv), d * beat * 1.6), t0 + s * beat, g=0.34, buf=low)
        if b % 8 >= 4:                   # bell arpeggio on every other phrase
            for i, n in enumerate(ARP[b % 4]):
                add(bell(hz(n), beat * 1.2), t0 + i * beat * 2 / 3, pan=0.3 if i % 2 else -0.3, g=0.07)
    else:
        add(pluck_bass(hz(BASS[b % 4]), bar * 0.9), t0, g=0.28, buf=low)
    if b >= 1:
        for s in (0, 2) + ((2.75,) if b % 2 else ()):   # four-on-the-floor-ish without being EDM
            add(kick, t0 + s * beat, g=0.62)
            i = int((t0 + s * beat) * SR); j = min(N, i + int(0.24 * SR))
            if i < N: PUMP[i:j] = np.minimum(PUMP[i:j], 0.55 + 0.45 * (np.arange(j - i) / (0.24 * SR)) ** 0.7)
        if full:
            for s in (1, 3): add(clap, t0 + s * beat, pan=0.05, g=0.34)
        for i16 in range(16):
            v = (0.11, 0.05, 0.08, 0.05)[i16 % 4]
            if i16 % 4 == 2 and full: add(ohat, t0 + i16 * s16, pan=0.2, g=0.06)
            else: add(hat, t0 + i16 * s16 + (0.012 if i16 % 2 else 0), pan=-0.22, g=v)
for b in range(nbars):   # soft sustained pad under everything, so the groove never drops to silence
    t0 = b * bar; tp = t_(bar * 1.05)
    for k, n in enumerate(CHORDS[b % 4]):
        f = hz(n - 12)
        x = (np.sin(2 * np.pi * f * tp) + 0.5 * np.sin(2 * np.pi * f * 1.004 * tp + k) + 0.25 * np.sin(2 * np.pi * 2 * f * 0.997 * tp)) *             np.minimum(1, tp / 0.35) * np.minimum(1, (bar * 1.05 - tp) / 0.3)
        add(x, t0, pan=(k - 1.5) * 0.25, g=0.035, buf=keys)
for buf in (keys, low):
    L[:] += buf[0] * PUMP; R[:] += buf[1] * PUMP
# a little stereo room
for d, g in ((0.023, 0.2), (0.041, 0.16), (0.067, 0.12), (0.097, 0.08)):
    s = int(d * SR); L[s:] += 0.55 * g * R[:-s]; R[s:] += 0.55 * g * L[:-s]
mix = np.stack([L, R], 1)[: int(LEN * SR)]
fade = int(2.0 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]; mix[: int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))[:, None]
mix = mix / max(1e-9, np.max(np.abs(mix)))
mix = np.tanh(2.2 * mix) / np.tanh(2.2)      # gentle glue compression: fuller, less peaky
mix = mix / max(1e-9, np.max(np.abs(mix))) * 0.89
wav = out[:-4] + ".wav"
with wave.open(wav, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", out], check=True)
os.remove(wav)
print(f"{out}: {LEN}s at {BPM:g} BPM")
