---
name: finance-explainer
description: Make faceless TikTok money/mindset explainer videos in a black-and-white glowing-vector style (paradox hook, calm female AI narrator, pills + counters, one continuous camera, sound on every beat), from research to a 60 fps render. Use when the user asks for a finance/mindset TikTok, "The Saver"-style video, the cryothum style, the finance kit, or /finance-explainer.
---

# Finance explainer videos (cryothum-style)

Everything lives in this repo. Read in this order:
1. `STYLE_BIBLE.md`: the measured look, motion, hook, voice, sound and 9-beat script shape. Follow it.
2. `BUILD_PLAN.md`: the stages, with a review gate after each one. Topic scoring and candidates are in `scripts/SCRIPTS.md`.
3. `TOOLS.md`: the stack (HyperFrames, not Blender). `kit/KIT.md`: the parts and motion helpers.
4. `episodes/ep01-saver/`: a complete worked episode. Copy it for new videos.

## Pipeline (one video)
1. **Research** (optional): `tools/run_actor.py APIFY_n clockworks~free-tiktok-scraper in.json out.json 0.3`
   (keys in `~/.env`, never printed). To study a reference video: `tools/contact_sheet.py`, `tools/frame_stats.py`,
   `tools/audio_study.py` (venv `~/.venvs/vidstudy`: demucs, faster-whisper, librosa, pyloudnorm) and
   `tools/motion_stats.py` (target: 0% still steps).
2. **Script**: 190–210 words, 9 beats, a paradox hook, no question or "how" opener. Score topics as in `scripts/SCRIPTS.md`.
   Check any money math with Python.
3. **Voice**: `python3 -I tools/tts_ts.py <voice id> script.txt out_base 1.0 0.5 0.2` (ElevenLabs `SOUND_KEY`; Voice
   Library ids work directly). Default voice: Wren `bw7U2BkuPkNT7YOsif4t`. Target 2.85–3.0 words/s, first word at 0.0 s.
4. **Sound**: `tools/el_sfx.py OUT specs.json` (custom sound effects) and `tools/el_music.py OUT.mp3 74 "<prompt>"`
   (original music bed). Reusable Pixabay UI sounds (pop, click-soft, key-press, whoosh, chime, sparkle, ping) are not
   in this repo: copy them from any Pixabay pack into `video/assets/audio/sfx/`.
5. **Build**: copy `episodes/ep01-saver/video/`, run `npx --yes hyperframes@0.10.4 init` if needed and
   `cd ../../kit && npm i` (Lucide icons). Write `src/scenes/s*.html` with the macros listed at the top of `build.py`.
   Every time is given as a spoken word: `T(wordIndex)`. Fill `src/scenes.json` and `src/sfx.json`, then
   `python3 -I build.py && npx hyperframes check --json`.
6. **Look**: `npx hyperframes snapshot --at …` (`--against ref.mp4` for side by side). Fix overlaps, empty frames and dead
   stretches. Every scene gets the life layer automatically (breathing figures, motes, spotlight ring); add a beat at
   least every ~1.5 s.
7. **Render**: `npx hyperframes render --fps 60 -o renders/x.mp4` (about 8 min for 72 s). Mix target −15 to −16.5 LUFS.

## Rules
- 16:9 1920×1080 first (TikTok shows it letterboxed), then test a 9:16 version. Grayscale only. No captions, only pills
  and labels. Text ≥ 28 px.
- Never animate an element that has its own `transform="translate()"`: animate an inner `<g>` (see `kit/KIT.md`).
- Show the user each stage with 2–3 options; never publish without an explicit yes. Add "Not financial advice" to the
  caption.
- Copy the style only: original topics, scripts, art and music. Don't reuse the reference's audio or footage.
