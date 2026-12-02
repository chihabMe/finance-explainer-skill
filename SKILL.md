---
name: finance-explainer
description: Make faceless TikTok money/mindset explainer videos in a black-and-white glowing-vector style (paradox hook, calm female AI narrator, pills + counters, ~20 short prop scenes, one continuous camera, sound on every beat, uplifting music bed), in 16:9 and a 9:16 vertical cut, from research to a 60 fps NVIDIA render. Use when the user asks for a finance/mindset TikTok, "The Saver"/"The Hardest Worker"-style video, the cryothum style, the finance kit, a vertical version, or /finance-explainer.
---

# Finance explainer videos (cryothum-style)

Everything lives in this repo. Read in this order:
1. **`PLAYBOOK.md`**: the recipe behind the best build so far (ep02 draft 4). It covers ~20 short prop scenes,
   varied seams, an ending in short beats, text sizes, ~390 sound cues, the music, QA, the NVIDIA render and the 9:16
   cut. **Follow it by default.**
2. `STYLE_BIBLE.md`: the measured look, motion, hook, voice, sound and 9-beat script shape.
3. `BUILD_PLAN.md`: the stages, with a review gate after each one. Topic scoring and candidates are in `scripts/SCRIPTS.md`.
4. `kit/KIT.md`: the parts, macros and motion helpers. `TOOLS.md`: the stack (HyperFrames, not Blender).
5. **`episodes/ep02-hardest-worker/`**: the template to copy.
   - `video/` is 16:9; `video_v/` is 9:16.
   - `src/make_sfx.py` holds the sound cues; `src/make_vertical.py` is the worked re-layout example.
   - `ep01-saver/` is the older, simpler first episode.

## Pipeline (one video)
1. **Research** (optional):
   - Scrape with `tools/run_actor.py APIFY_n clockworks~free-tiktok-scraper in.json out.json 0.3`. Keys are in
     `~/.env`; never print them.
   - To study a reference video: `tools/contact_sheet.py`, `tools/frame_stats.py`, `tools/audio_study.py` and
     `tools/motion_stats.py` (target: 0% still steps).
2. **Script**: 190–210 words, 9 beats, a paradox hook, no question or "how" opener. Score topics as in
   `scripts/SCRIPTS.md`. Check any money maths with Python.
3. **Voice**: `python -I tools/tts_ts.py <voice id> script.txt out_base 1.0 0.5 0.2` (ElevenLabs `SOUND_KEY`).
   - On the free plan use the premade **Sarah** `EXAVITQu4vr4xnSDxMaL`. Library voices such as Wren
     `bw7U2BkuPkNT7YOsif4t` need a paid plan.
   - Free offline fallback: `tools/kokoro_tts.py af_heart script.txt out_base 0.95 0.5`.
   - Target 2.85–3.0 words/s, first word at 0.0 s.
4. **Sound**:
   - Sound effects: `tools/synth_audio.py OUT_DIR SECONDS` makes an original set, or copy
     `episodes/ep02-hardest-worker/audio/sfx/`. `tools/el_sfx.py` makes custom ElevenLabs effects.
   - Music: an uplifting mid-tempo instrumental at volume 0.14. Use a Pixabay track; ask before downloading. Free
     originals: `tools/synth_pop.py` or `synth_audio.py`. Paid: `tools/el_music.py`.
5. **Build**:
   1. Copy `episodes/ep02-hardest-worker/video/` to a new episode folder, leaving out `renders/`, `node_modules/` and
      `.hyperframes/`.
   2. Set a new `id` in `meta.json`.
   3. Run `cd kit && npm i` once, for the Lucide icons.
   4. Replace `src/words.json`, `assets/audio/vo.mp3` and `src/scenes.json` (scene starts as `"w:<word>-0.15"`,
      `end` = last word + ~0.6 s).
   5. Write `src/scenes/s*.html` using the macros at the top of `build.py`. Every time is a spoken word: `T(wordIndex)`.
   6. Write `src/make_sfx.py`.
   7. Run `python -I src/make_sfx.py && python -I build.py && npx --yes hyperframes@0.10.4 check --json`.
6. **Look**: run `npx --yes hyperframes@0.10.4 snapshot --at …` and make contact sheets (PLAYBOOK §6). Fix overlaps,
   small text, empty frames and dead stretches.
7. **Render** on the NVIDIA GPU, always:
   ```
   powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\finance-explainer-skill\tools\render_nvidia.ps1" -Project <abs video dir> -Out <abs path>\renders\x.mp4
   ```
   - It takes about 6 min for 69 s of 16:9 and about 20 min for 9:16.
   - Never use plain `npx hyperframes render`: on this laptop "auto" lands on the AMD iGPU, then falls back to
     software.
   - Never use bare `--gpu`: it picks AMD's encoder, and NVENC needs driver 610+.
   - Then normalize to −15.5 LUFS (PLAYBOOK §5).
8. **Vertical**: once the 16:9 is approved, make the 9:16 cut as in PLAYBOOK §8. Render, normalize and send both.

## Rules
- 16:9 1920×1080 first, then the 9:16 cut. Grayscale only. Background `#080808`.
- No captions, only pills and labels.
- Raw text ≥ 24 px in the world; pills and labels are scaled by `TS`.
- Never animate an element that has its own `transform="translate()"`. Animate an inner `<g>` instead (see `kit/KIT.md`).
- Ids must be unique within a scene.
- Show the user each stage with 2–3 options. Never publish without an explicit yes. Add "Not financial advice" to the
  caption.
- Copy the style only: original topics, scripts, art and music. Don't reuse the reference's audio or footage.
- Ask before any download, including music tracks.
