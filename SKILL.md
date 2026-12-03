---
name: finance-explainer
description: Make faceless TikTok money/mindset explainer videos in a black-and-white glowing-vector style (paradox hook, calm female AI narrator, pills + counters, ~20 short prop scenes, one continuous camera, sound on every beat, uplifting music bed), delivered as one Full HD 9:16 vertical file (1080×1920) only, from research to a 60 fps NVIDIA render. Use when the user asks for a finance/mindset TikTok, "The Saver"/"The Hardest Worker"-style video, the cryothum style, the finance kit, a vertical version, or /finance-explainer.
---

# Finance explainer videos (cryothum-style)

Everything lives in this repo. Read in this order:
1. **`PLAYBOOK.md`**: the recipe behind the best build so far (ep02 draft 4). It covers ~20 short prop scenes,
   varied seams, an ending in short beats, text sizes, ~390 sound cues, the music, QA, the NVIDIA render and the 9:16
   cut. **Follow it by default.**
2. `STYLE_BIBLE.md`: the measured look, motion, hook, voice, sound and 9-beat script shape.
   **`HOOKS_AND_RETENTION.md`**: how to write killer hooks and scripts that keep people watching (use for every script).
3. `BUILD_PLAN.md`: the stages, with a review gate after each one. Topic scoring and candidates are in `scripts/SCRIPTS.md`.
4. `kit/KIT.md`: the parts, macros and motion helpers. `TOOLS.md`: the stack (HyperFrames, not Blender).
5. **`episodes/ep02-hardest-worker/`**: the template to copy.
   - `video_v/` is 9:16: **copy this one for every new video.** `video/` is the older 16:9 build, for reference only.
   - `src/make_sfx.py` holds the sound cues; `src/make_vertical.py` is the worked re-layout example.
   - `ep01-saver/` is the older, simpler first episode.

## Pipeline (one video)
1. **Research** (optional):
   - Scrape with `tools/run_actor.py APIFY_n clockworks~free-tiktok-scraper in.json out.json 0.3`. Keys are in
     `~/.env`; never print them.
   - To study a reference video: `tools/contact_sheet.py`, `tools/frame_stats.py`, `tools/audio_study.py` and
     `tools/motion_stats.py` (target: 0% still steps).
2. **Script**: first apply the house rules in `HOOKS_AND_RETENTION.md` §0 (from our analytics, 2026-12-03): the
   hook is always **"A poor man… A rich man…"**, no slow middle (no belief beat at the start; a new number every
   3–4 s), big word-by-word captions, and a picture change on every phrase in the first 3 s. Goal: average watch
   time 15 s or more (it was 8.6 s). Otherwise: 190–210 words, 9 beats, no question or "how" opener. Score topics as in
   `scripts/SCRIPTS.md`. Check any money maths with Python.
   - **Follow `HOOKS_AND_RETENTION.md`.** Write 3 hooks and score them (6 tests, keep one with 10/12 or more; 9–15
     words). Use the retention table: loop A (why) closes at ~65%, loop B (the number) at ~60–70%, a re-hook every
     25–35 words, sentences linked with But/So/Because, an "Of course" concession, a principle line of 12 words or
     fewer, and a mirror close.
   - Run the swipe test (the viewer's question after every line) before generating the voice.
3. **Voice**: `python -I tools/tts_ts.py <voice id> script.txt out_base 1.0 0.5 0.2` (ElevenLabs `SOUND_KEY`).
   - Check words/second (target 2.85–3.0). Scripts with many spoken numbers come out slow at speed 1.0 (ep06: 2.68).
     Speed does not scale linearly: ep06 got 78.4 s at 1.0, 76.1 s at 1.08, 64.9 s at 1.15 and **73.6 s at 1.11**.
     Try 1.10–1.11 first.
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
8. **No other formats.** Deliver only the 9:16 Full HD file. Build in 9:16 from the start (copy `video_v/`, lay out
   scenes with the PLAYBOOK §8 rules). Don't make a 16:9 or any other format unless the user asks in that request.

9. **Publish folder**: put every finished video in `<project>/videos/NN-slug/` with
   - the final MP4,
   - `thumbnail.png`: a 1080×1920 cover that **hooks**, made with `python -I tools/make_thumbnail.py thumbnail.json`
     (spec format at the top of the tool; keep the JSON next to the video). Rules:
     - Headline: a question or a claim of 2–3 words a line, 2 lines, huge ("WHO'S RICHER?", "HE EARNS 430× MORE").
       Never restate the whole hook sentence.
     - Show the paradox as a "vs" pair of rows: the thing that looks right but loses (dim number) against the thing
       that looks wrong but wins (glowing number). Use the video's own final numbers, and crop out any in-frame text.
     - Pill: a curiosity gap that doesn't give the answer away ("IT'S NOT WHO YOU THINK", "FOR 13 FEWER HOURS").
     - Look at the result before sending: nothing overlaps, everything sits inside y 240–1680.
   - `description.txt`: a full caption, about 800–1,100 characters (TikTok allows 4,000), in short lines with blank
     lines between blocks: (1) the hook line + one emoji (💸 ⏳ 🚗); (2) the story in 4–7 short lines with the video's
     real numbers (same as on screen); (3) one or two lines on why it happens, using the words people search for
     (lifestyle creep, pay yourself first, leverage, stealth wealth…); (4) the principle line on its own; (5) the
     comment question + 👇 and a one-line save nudge ("Save this for your next payday."); (6) for money maths, a
     "(Not financial advice. Illustration: …)" line with the assumption; (7) 5–6 hashtags: 3 broad (#money #mindset
     #rich / #success / #business) + 2–3 on the topic, picked from a small Apify search on the topic (no #fyp spam),
   - `README.md`: files, hook, 2–3 other caption options and why those hashtags; add a row to `videos/README.md`.

## Rules
- **Every video ships as one Full HD 9:16 vertical file: 1080×1920, 60 fps.** No 16:9 or other format unless the user asks.
  Before sending, check it with
  `ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 <file>`;
  anything other than 1080,1920,60/1 is a failed render. Never send a lower resolution.
- Grayscale only. Background `#080808`.
- **Big word-by-word captions** in the middle of the screen, synced to `words.json`, plus pills and labels
  (`HOOKS_AND_RETENTION.md` §0). The kit has no caption macro yet: add one to `build.py` with the next video.
- Raw text ≥ 24 px in the world; pills and labels are scaled by `TS`.
- Never animate an element that has its own `transform="translate()"`. Animate an inner `<g>` instead (see `kit/KIT.md`).
- Ids must be unique within a scene.
- Show the user each stage with 2–3 options. Never publish without an explicit yes. Add "Not financial advice" to the
  caption.
- Copy the style only: original topics, scripts, art and music. Don't reuse the reference's audio or footage.
- Ask before any download, including music tracks.
