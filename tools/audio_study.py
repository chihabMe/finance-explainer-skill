"""Audio study of a narrated video: stems, word timings, pace, pauses, loudness, pitch, music tempo, SFX hits.

usage: ~/.venvs/vidstudy/bin/python -I audio_study.py WAV OUT_DIR
Needs demucs, faster-whisper, librosa, pyloudnorm, soundfile in the venv. Writes:
  OUT_DIR/stems/htdemucs/<name>/{vocals,no_vocals}.wav, OUT_DIR/<name>.words.json, OUT_DIR/<name>.stats.json
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, librosa, pyloudnorm as pyln

wav, out = sys.argv[1], sys.argv[2]
name = os.path.splitext(os.path.basename(wav))[0]
os.makedirs(out, exist_ok=True)
stem_dir = os.path.join(out, "stems", "htdemucs", name)
if not os.path.exists(os.path.join(stem_dir, "vocals.wav")):
    subprocess.run([sys.executable, "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", os.path.join(out, "stems"), wav], check=True)
voc, nov = os.path.join(stem_dir, "vocals.wav"), os.path.join(stem_dir, "no_vocals.wav")

# word timings
from faster_whisper import WhisperModel
model = WhisperModel(os.path.expanduser("~/.cache/whisper-small.en"), device="cpu", compute_type="int8")
segs, _ = model.transcribe(librosa.load(voc, sr=16000, mono=True)[0], word_timestamps=True, vad_filter=False)
words = [{"w": w.word.strip(), "t0": round(w.start, 3), "t1": round(w.end, 3)} for s in segs for w in s.words]
json.dump(words, open(os.path.join(out, name + ".words.json"), "w"), indent=0)

gaps = np.array([b["t0"] - a["t1"] for a, b in zip(words, words[1:])])
speech = words[-1]["t1"] - words[0]["t0"]
meter = pyln.Meter(44100)
def lufs(p):
    y, sr = sf.read(p)
    if sr != 44100: y = librosa.resample(y.T, orig_sr=sr, target_sr=44100).T
    return round(meter.integrated_loudness(y), 1)

yv, sr = librosa.load(voc, sr=22050, mono=True)
f0, vflag, _ = librosa.pyin(yv, fmin=65, fmax=400, sr=sr, frame_length=2048)
f0v = f0[~np.isnan(f0)]
ym, _ = librosa.load(nov, sr=22050, mono=True)
tempo, beats = librosa.beat.beat_track(y=ym, sr=sr)
rms = librosa.feature.rms(y=ym)[0]
on = librosa.onset.onset_detect(y=ym, sr=sr, units="time", backtrack=False, delta=0.25)
# loud transient hits in the non-vocal stem (likely SFX): onset strength well above median
env = librosa.onset.onset_strength(y=ym, sr=sr)
times = librosa.times_like(env, sr=sr)
peaks = librosa.util.peak_pick(env, pre_max=10, post_max=10, pre_avg=30, post_avg=30, delta=np.percentile(env, 97) - np.median(env), wait=10)
stats = {
    "words": len(words), "speech_s": round(speech, 2), "wps": round(len(words) / speech, 2),
    "first_word_s": words[0]["t0"], "last_word_s": words[-1]["t1"],
    "gap_median_s": round(float(np.median(gaps)), 3), "gap_p90_s": round(float(np.percentile(gaps, 90)), 3),
    "gap_max_s": round(float(gaps.max()), 3), "gaps_over_0.4s": int((gaps > 0.4).sum()),
    "longest_gaps": sorted([(round(float(g), 2), words[i]["w"], words[i + 1]["w"], words[i]["t1"]) for i, g in enumerate(gaps)], reverse=True)[:8],
    "lufs_mix": lufs(wav), "lufs_vocals": lufs(voc), "lufs_no_vocals": lufs(nov),
    "voice_f0_median_hz": round(float(np.median(f0v)), 1), "voice_f0_p10_p90": [round(float(np.percentile(f0v, 10)), 1), round(float(np.percentile(f0v, 90)), 1)],
    "music_tempo_bpm": round(float(np.atleast_1d(tempo)[0]), 1),
    "no_vocals_rms_db_median": round(float(20 * np.log10(np.median(rms) + 1e-9)), 1),
    "sfx_candidate_hits_s": [round(float(times[p]), 2) for p in peaks],
}
json.dump(stats, open(os.path.join(out, name + ".stats.json"), "w"), indent=1)
print(name, json.dumps(stats))
