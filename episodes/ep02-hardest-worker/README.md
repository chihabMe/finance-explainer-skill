# ep02 "The Hardest Worker" (draft 1)

Script 2A from `scripts/SCRIPTS.md` (207 words, 9 beats, paradox hook, no call to action). 16:9, 1920×1080, 60 fps, 69.1 s.

## Voice
ElevenLabs premade voice **Sarah** (`EXAVITQu4vr4xnSDxMaL`, stability 0.5, style 0.2, speed 1.0): 68.46 s, 3.02 words/s,
median pitch ~205 Hz, first word at 0.0 s. Made with `tools/tts_ts.py`.
- **Wren** (the skill's default) is refused on the free ElevenLabs plan: "Free users cannot use library voices via the
  API". On a paid plan, swap it in with one command (below).
- Backup take: **Bella** (`hpp4J3VqNfWAUOO0d1Us`) in `audio/vo_bella.*` (70.15 s, 2.95 words/s, ~213 Hz).
- Free offline fallback: `tools/kokoro_tts.py af_heart script.txt audio/vo_x 0.95 0.5` (Kokoro, word times from its own
  phoneme durations), in `audio/vo_af_heart.*`.

## Sound
- `audio/music_bed.mp3`: an original lo-fi bed composed in code (`tools/synth_audio.py`: Rhodes-style FM chords, soft
  kick, rim, swung hats, sub bass, ~82 BPM). ElevenLabs Music needs a paid plan; OpenRouter's Lyria needs $0.50 credit.
- `audio/sfx/`: pop, click-soft, tick, whoosh-short, ping, chime, thud, swell, sparkle, rise, coin-soft (same script),
  plus ep01's ElevenLabs `stamp`. 171 cues in `video/src/sfx.json`, written by `video/src/make_sfx.py`.

## Draft 2 (visual pass)
- Every label and pill is 1.35× bigger (`TS` in `build.py`), and every camera is tighter (zoom 1.2–1.56 instead of
  ~1.0), so the subjects fill the frame and the text reads in the TikTok feed. Draft 1 is kept in `video/src_v1/`.
- s6 was rebuilt: the two cooks from s5 each get one identical HOUR card; the kitchen hour pays one coin, the recipe hour
  copies onto 12 phones that keep paying (×1 → ×50+).
- s9 was rebuilt: tight on the wheel (X on HOW HARD YOU WORK), pan to the hero, the hour fills, then a pull back to 16
  hour blocks with the closing line LEVERAGE MULTIPLIES IT.
- Kit fix: `K.camMove` no longer repeats `svgOrigin` on every tween. Repeating it made GSAP's smoothOrigin compensation
  pile up, and after a few moves the camera landed 100+ px off target (draft 1's s5 and s9).

## Draft 3 (reference-style pass)
Rebuilt to match the reference's *style* (same script and voice; all art and music original). Draft 2 is in `video/src_v2/`.
- **16 scenes instead of 9** (~4.3 s each, like the reference), each built around one specific multi-part prop:
  EFFORT→MONEY belief graph · rope haul with WORK/PAY bars · punch-clock machine (time card, 7-segment HOURS, pipe, coin
  jar) · THE DEAL card + glass ceiling crushing the income bars · 24-segment day dial selling price tags into a SOLD OUT
  board · two cooks with 5-star SKILL cards · kitchen (flames, steaming pot, order tickets, pass, cash register) · studio
  (ring light, tripod camera with REC, clapperboard) · night (phone playing, VIEWS rolling, cook asleep) · split screen
  SAME SKILL / SAME HOUR · paid once vs 12 paying phones · hourglass with a SOLD tag vs a copy machine (gears, chimney,
  conveyor, COPIES ×128) · lever · busiest vs richest with 7-segment scoreboards · the ×16 close.
- **Varied seams**: whip pans, vertical drops, zoom-throughs and one carry-over cut (s11 → s12 share a frame).
- **Look**: charcoal background `#080808`, line work 2–2.5 px.
- **Music**: "Sea Foam" by Diamond_Tunes (https://pixabay.com/music/funk-sea-foam-354606/), an uplifting synth-pop
  instrumental under the Pixabay Content License (free for commercial use, no attribution required, not Content ID
  registered when downloaded on 2026-12-02). Original file: `video/assets/audio/pixabay/`; copied to `music_bed.mp3`
  and mixed at 0.14 (about 11 dB under the voice). Earlier beds kept: `music_bed_synth110.mp3` (made with
  `tools/synth_pop.py`) and `music_bed_lofi82.mp3`.
- 312 sound cues re-timed in `video/src/make_sfx.py`.

## Draft 4 (ending rebuilt, text enlarged, empty shots filled)
Draft 3 is kept in `video/src_v3/`. 20 scenes instead of 16.
- **New ending in 7 short beats** (2.4–4.2 s each) instead of 3 long ones:
  - s14 EFFORT: shoving a $ boulder up a slope toward a MAX flag while an ENERGY bar drains.
  - s15 LEVERAGE: the hero drops onto a lever and every bounce pays (×1 → ×10).
  - s16 BUSIEST vs RICHEST: a frantic crowd with ringing phones and flying papers, beside a calm hero in an armchair whose laptop keeps paying.
  - s17 Scoreboards: both sides show the SAME 8 HOURS, then the hero's hour fans out to six machines, TIMES PAID climbs to 06, and "=" becomes "<".
  - s18 The wheel callback: hours climb to 16H while TIMES PAID stays 1, and HOW HARD YOU WORK gets struck through.
  - s19 Orbit: coins join an orbit around the hour, one per word.
  - s20 Final image: a glass hour fills with light, then the camera pulls back to a field of glowing hours running to the horizon, with ×1,000 and LEVERAGE MULTIPLIES IT.
- **Small text enlarged** to at least 24 px in the world (about 30+ px on screen): HOURS, COPIES, RECIPE, REC, WORK/PAY, ORDERS.
- **Empty shots filled:**
  - Each cook gets a counter, one with a steaming pot and one with a chopping knife.
  - The kitchen gets heat lamps, and its ticket rail refills as orders come off.
  - The bed and the sleeping cook are 1.45× bigger.
- 389 sound cues.

## Vertical cut (9:16, 1080×1920)
A separate project in `video_v/`, so the 16:9 version in `video/` is untouched.
- **Frame size** comes from `"format": {"w": 1080, "h": 1920, "ts": 1.45}` in `src/scenes.json`. The kit's camera math now reads `window.KDIM`, and the default stays 1920×1080.
- **Re-layout:** `src/make_vertical.py` converted the draft 4 scenes once.
  - Side-by-side parts are stacked top and bottom: both cooks, busiest/richest, the two scoreboards, the hourglass vs the copy machine, the deal card over the ceiling, and the dial over the SOLD OUT board.
  - Readouts move under their subject.
  - Long pills shrink to fit the width.
  - Every camera is re-aimed for the tall frame, leaving the bottom ~20% clear for TikTok's caption and buttons.
  - The kitchen's heat lamps are hidden here.
- Scene edits for the vertical cut go in `video_v/src/scenes/` directly. Don't re-run `make_vertical.py` on an edited copy.

## Rebuild and render (always on the NVIDIA GPU)
```bash
cd video && python -I src/make_sfx.py && python -I build.py && npx --yes hyperframes@0.10.4 check --json
powershell -ExecutionPolicy Bypass -File ~/.claude/skills/finance-explainer-skill/tools/render_nvidia.ps1 -Project . -Out renders/ep02.mp4
```
Then normalize: `ffmpeg -i renders/ep02.mp4 -c:v copy -af loudnorm=I=-15.5:TP=-1.5:LRA=11 -c:a aac -b:a 192k out.mp4`.
Swap the voice: `python -I ../../tools/tts_ts.py <voice id> script.txt audio/vo_x 1.0 0.5 0.2`, copy the `.mp3` to
`video/assets/audio/vo.mp3` and the `.words.json` to `video/src/words.json`, set `end` in `src/scenes.json` to the last
word + ~0.6 s, rebuild. Every animation and sound is tied to a word index, so all cues move with the new voice.

Windows note: paths under `.hyperframes/artifacts` can pass 260 characters; copy snapshot frames somewhere short
before opening them with Python.

## Post caption
*Hard work fills the hour. Leverage multiplies it.* #money #mindset #business #success #entrepreneur · Not financial advice.
