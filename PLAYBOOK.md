# Playbook: how to make a video at the ep02 "draft 4" level

`episodes/ep02-hardest-worker/` is the reference build: about 8/10 against the reference channel's 8.5–9. Copy it for
every new video (`video/` = 16:9, `video_v/` = 9:16). This file says what made it work. `STYLE_BIBLE.md` has the
measurements behind it. Every number below was tested on ep02; don't go under it.

## 1. Structure: ~20 short scenes, each with one prop
- **18–22 scenes for a ~69 s script, each 2.4–4.5 s long** (the reference averages ~4.3 s). Open a new scene on
  every new idea in the script, not every sentence. Scene starts go in `src/scenes.json` as `"w:<word>-0.15"`.
- **Each scene is built around one specific prop made of several parts**, never a lone icon. ep02 examples:
  - a punch clock with a time card, 7-segment HOURS display, a pipe and a coin jar;
  - a kitchen with flames, a steaming pot, an order-ticket rail, a pass and a cash register;
  - a studio with a ring light, a tripod camera with REC, and a clapperboard;
  - a copy machine with gears, a chimney, a conveyor and COPIES ×128;
  - a lever the hero drops onto, where every bounce pays.

  Draw the script's words literally: "push harder" becomes a rope haul, "sold out" becomes a SOLD OUT board.
- **A new visual event every 1.2–1.5 s**, each timed to a spoken word with `T(i)`. Events include a pill, a counter
  step, a stamp, a coin, a camera push or a gesture.
- **No empty shots.** Every scene has ambient life on top of the automatic life layer. ep02 used:
  - steam from pots, a knife chopping, flames flickering;
  - ticket rails that refill (a new ticket drops in after each one is taken);
  - phones that keep ringing, orbits turning, gears spinning.

  If a frame would sit still for about 1 s, add something that moves.

## 2. Seams: vary them and never repeat one twice in a row
Use `K.enter` / `K.exit` with the same mode on both sides of a cut. ep02 used five of each kind:
- **right**: a whip pan; the default.
- **down**: the next scene drops in from above.
- **zoom**: dive into an object, such as the hour block in s19 → s20. Pass zx, zy.
- **none**: carry-over; the next scene opens on this scene's last frame (s11 → s12).

Give each seam a sound in `make_sfx.py`:
- whip: a whoosh;
- drop: a whoosh plus a thud;
- zoom: a rise plus a whoosh;
- carry-over: nothing.

## 3. The ending: short beats, then a real final image
- Split the last third of the script into **6–8 beats of 2.4–4.2 s**. Don't use 2–3 long scenes; long scenes are
  where draft 3 lost attention.
- Bring back the opening prop as a callback. ep02 struck through "HOW HARD YOU WORK" on the wheel from s9.
- Show the payoff as a **scoreboard**: the same input on both sides (`K.seg` 7-segment: SAME 8 HOURS), then the hero's
  side multiplies (TIMES PAID 01 → 06) and "=" turns into "<".
- **Final image:** a pull-back that shows the scale. ep02 ended on a field of glowing hour blocks running to the
  horizon, with ×1,000 and the headline. Hold it for the last ~1.5 s. The voice ends on the last frame.

## 4. Text and readability
- Pills and labels go through `TS` (text scale): 1.35 for 16:9, 1.45 for 9:16, set in `scenes.json` → `format.ts`.
- **Raw `<text>` in scene files: at least 24 px in world units**, and more when the camera is zoomed out. This covers
  digits on props, REC, ORDERS, HOURS and the like.
- Cameras sit at **zoom 1.0–1.6** so the subject fills the frame. Draft 1 at ~1.0 was too small on a phone.
- ALL CAPS on pills and labels. One pill per idea, popped on the exact word.

## 5. Sound
- **Voice:**
  - Default voice: ElevenLabs premade **Sarah** `EXAVITQu4vr4xnSDxMaL` (stability 0.5, style 0.2, speed 1.0).
  - Library voices like Wren are refused on the free API plan.
  - Free offline fallback: `tools/kokoro_tts.py`.
  - First word at 0.0 s; target 2.9–3.0 words/s.
- **Sound effects:** **~350–400 quiet cues** for a 69 s video (ep02 has 389), all in `src/make_sfx.py`.
  - Each cue is tied to a word (`"w:<i>+<offset>"`) or a scene time (`"t:<s>"`), so changing the voice moves every
    cue with it.
  - Volumes run 0.12–0.55.
  - Match the sound to the motion:
    | Visual event | Sound |
    |---|---|
    | pill | pop |
    | counter step | tick |
    | coin | coin-soft |
    | stamp or drop | thud + stamp |
    | payoff | chime / sparkle / swell |
    | camera seam | as in §2 |
  - Original sounds: `tools/synth_audio.py OUT_DIR SECONDS` writes the sfx set; ep02's set is in
    `episodes/ep02-hardest-worker/audio/sfx/`.
- **Music:** an uplifting, mid-tempo instrumental at `music_volume` **0.14** in `scenes.json` (about 11 dB under the
  voice), with a 1.2 s fade out.
  - ep02 uses "Sea Foam" by Diamond_Tunes from Pixabay (Pixabay Content License, free for commercial use).
  - **Ask the user before downloading any track.**
  - Free original alternatives: `tools/synth_pop.py` (chill-pop, 110 BPM) or `tools/synth_audio.py` (lo-fi).
- **Master:** normalize the render to −15.5 LUFS:
  ```
  ffmpeg -v error -y -i raw.mp4 -c:v copy -af loudnorm=I=-15.5:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k final.mp4
  ```

## 6. Quality checks before rendering
1. `python -I src/make_sfx.py && python -I build.py && npx --yes hyperframes@0.10.4 check --json`.
   - The output has log lines before the JSON; parse it from the first `{` with `json.JSONDecoder().raw_decode`.
   - These warnings are harmless here: `composition_file_too_large`, `gsap_tween_tail`, `dead_stretch`.
2. Take snapshots at 2–3 moments per scene with `npx --yes hyperframes@0.10.4 snapshot --at ...`.
   - Copy the frames to a short path first, because `.hyperframes/artifacts` paths pass Windows' 260-character limit.
   - Tile them into contact sheets with ffmpeg `xstack`.
   - Look for: overlaps, text under 24 px, empty corners, a pill wider than the frame, props cut off by the frame,
     and scenes that open empty.
3. **Unique ids.** A prop id that matches another id silently breaks the scene. In ep02, the 7-segment display
   `s17-hL` collided with the hour block `s17-hL`, so its digits never lit. Also follow the KIT.md rule against
   suffixes like `-cam`.

## 7. Render: always on the NVIDIA GPU
```
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\finance-explainer-skill\tools\render_nvidia.ps1" -Project <abs video dir> -Out <abs dir>\renders\x.mp4
```
- Use absolute paths and a short output name. The script fails if a frame was not drawn on the NVIDIA card.
- Expect about 6 min for 69 s of 16:9 and about 20 min for 9:16.
- Check the output is Full HD vertical (1080×1920, 60 fps) with ffprobe before sending.
- Never use plain `npx hyperframes render`: it lands on the AMD iGPU or software rendering.

## 8. Vertical 9:16 (1080×1920): the only delivered format
Every video is delivered as one 9:16 Full HD file (1080×1920, 60 fps), nothing else unless the user asks. For a new
video, copy `episodes/ep02-hardest-worker/video_v/` (already set to 1080×1920) and lay every scene out with the rules in
step 3 from the start. To turn an existing 16:9 build into 9:16:
1. Copy `video/` to `video_v/` without `renders/`, `node_modules/` or `.hyperframes/`. Set `"id"` in `meta.json` to
   something new.
2. In `src/scenes.json` add `"format": {"w": 1080, "h": 1920, "ts": 1.45}`.
   - `build.py` reads it: frame size, text scale, and `window.KDIM`.
   - The kit's camera and seam maths read `window.KDIM`, so `K.camSet`, `K.enter`, `K.exit` and `K.punch` frame
     correctly with no other change.
3. Re-lay out each scene. `episodes/ep02-hardest-worker/video_v/src/make_vertical.py` is a worked example: one
   function per scene, string edits with `R()` and `wrap()`.
   - **Stack side-by-side parts top and bottom.** Wrap a part in `<g transform="translate(dx dy)">`, and never
     move an element that is animated itself. Two cooks, busy vs rich, and the two scoreboards all become top over
     bottom.
   - **Move readouts under their subject**, not beside it.
   - **Fit pills to the width.** A pill is about `chars × 0.83 × size × TS + 60` world units wide; keep it under
     `1080 / zoom`. Shrink long pills to `size=22`, or to `size=14` under a 2× zoom. Split long headlines into two
     `<tspan>` lines.
   - **Re-aim every camera.** The visible world area is `1080/s × 1920/s` around (x, y). Set the camera's y to the
     content centre + 80/s.
   - **Safe zone:** keep content between screen y 180 and 1600. The bottom ~20% sits under TikTok's caption and
     buttons, and the right ~15% under its buttons.
   - Hide decoration that no longer fits; ep02 hid the kitchen's heat lamps.
4. Edit the vertical scene files directly from then on. Don't re-run the converter on an edited copy.
5. Check, take snapshots of every scene, then render, normalize and send the 9:16 file.
