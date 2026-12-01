# ep01 "The Saver" (draft 1)

Script 1A from `scripts/SCRIPTS.md` (202 words), voice **Wren** (ElevenLabs library `bw7U2BkuPkNT7YOsif4t`,
stability 0.5, style 0.2, speed 1.0): 70.96 s, 2.85 words/s. 16:9, 1920×1080, 60 fps, 71.8 s.

## Files
- `audio/vo_wren.mp3` + `.words.json`: the voice and its word timings. Every animation and sound is timed to a word.
- `audio/music_bed.mp3`: an original 74 s bed composed with ElevenLabs Music (warm lo-fi, Rhodes, soft drums).
- `audio/sfx/`: ElevenLabs-generated sounds (`coin_jar`, `coin_tick`, `stamp`, `vault`, `drain`), plus Pixabay-licence
  sounds (`pop`, `click-soft`, `key-press`, `whoosh*`, `chime`, `sparkle`, `ping`, `impact-bass-1`; see `PIXABAY_CREDITS.md`).
- `video/`: the HyperFrames project.
  - `src/scenes/s1…s9.html`: the 9 scenes, written with the kit macros.
  - `src/scenes.json`: where each scene starts (as a spoken word).
  - `src/sfx.json`: 76 sound cues, each tied to a word.
  - `build.py` writes `compositions/` and `index.html`. Never edit those by hand.

## Rebuild and render
```bash
cd episodes/ep01-saver/video && python3 -I build.py && npx hyperframes check --json && npx hyperframes render --fps 60 -o renders/ep01_saver.mp4
```
Swap the voice: generate a new take with `tools/tts_ts.py <voice id> scripts/s1_saver.txt audio/vo_x`, copy the
`.mp3` into `video/assets/audio/vo_wren.mp3` and its `.words.json` into `video/src/words.json`, then rebuild. All cues
move with the words.

## Post caption
*Saving collects money. Owning grows it.* #money #mindset #investing #finance #rich · Not financial advice.
