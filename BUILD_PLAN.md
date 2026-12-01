# Build plan: original finance videos in the @cryothum style

Each stage ends at a **gate**: you review it and pick from 2–3 options before the next stage starts. No full video is
made before you approve the stages before it. Style rules are in `STYLE_BIBLE.md`, tools in `TOOLS.md`.

## Status (1 Dec 2026)
- Stage 0: format decided: **16:9 for video 1, then a 9:16 version of the same video as a test.** Voice and the first 3 topics are still open.
- Stage 1: kit built in `kit/` (see `kit/KIT.md`); review files in `kit/review/`, render `kit/renders/kit_stage1_v3.mp4`. agy review skipped (user, 1 Dec).
- Stage 2: 3 scripts with 3 openings each in `scripts/SCRIPTS.md`; recommended: Script 1A "The Saver". Waiting for your pick + voice.

## Stage 0: decisions at this gate
1. **Format (TikTok only).** All of cryothum's numbers come from TikTok, so 16:9 is not holding them back there.
   - **A) 16:9 like them (recommended for video 1).** This is the exact format behind 319K median views. The video
     sits in the middle band of the phone screen, so TikTok's buttons on the right and the caption at the bottom never
     cover the art, and the black background merges with TikTok's black bars. The cost: the art is small on a phone,
     so labels need to be larger than theirs (micro labels ≥ 28 px at 1080p).
   - **B) 9:16 vertical.** Fills the screen, but nobody in this style has proven it yet. Side-by-side comparisons have
     to be stacked, and the art must stay out of TikTok's right ~15% and bottom ~20%.
   - **C) Test both.** Build video 1 in 16:9, then post the same video as a 9:16 version a few days later and compare
     2-second retention and views. The scene files are reused; only the layout changes.
2. **Voice:** 2,591 female ElevenLabs library voices were scored against their narrator's isolated voice
   (`research/.../voices/ranking.json`; the same speaker would score ≈0.94+). The calm American ones at the top:
   - **Meshia Veronica Lindsey**, "Quiet and Calm" (0.858), `MlVZzS5VbhFHI1sPRoUX`
   - **Wren**, "Warm Conversational Instructor" (0.824), `bw7U2BkuPkNT7YOsif4t`
   - **Deedee**, "Smooth, Warm, Caring" (0.824), `CF4EVEbKxu8itiyg2VLk`
   - Backup: **Veda Sky**, "Captivating, Engaging Host" (0.818), `OpvjiNROg0EnUm1CX4XP`

   Free previews are in `research/.../voices/*/previews/<id>.mp3`. At Stage 3 we generate the same 2 sentences with
   each so you can listen to them side by side.
3. **First topics:** pick 3 of the topic candidates below.

## Stage 1: kit (no video, just parts)
In `kit/`, a HyperFrames project with reusable pieces, checked as still frames:
- `World`: one big canvas, camera group, and helpers for camera moves (whip pan, push in, zoom through, board drop).
- `Backdrop`: black with vignette, dot grid, bokeh layer, grain, and a spotlight cone with a dashed floor ellipse.
- `Pawn`: head + body, white hero or grey other, arm poses (point / raise / cheer / chin / stop), prop slots (cap,
  blindfold, ponytail), and idle motion (sway, hop).
- `Pill`, `Label`, `Counter` (smooth money / step counts with a bump), `Card`, `Stamp` (X, check), `Badge`.
- Prop set (SVG): report card, scoreboard (7-segment), maze + orb, laptop shop, product cards, puzzle, gauge,
  STOP sign, machine with conveyor, info card, target + darts, stacked floors, chalkboard, door with light, wallet,
  brain, iceberg, scale, Venn circles, mind map, bar pair, J-curve, rocket.
- A `cue()` helper that turns a word index from the ElevenLabs timestamps into a timeline time, so every animation is
  tied to a spoken word.

**Gate 1:** a still sheet of the kit next to stills of theirs, plus a 6 s motion test (pawn, pill, counter, whip pan).
Reviewed by agy against v1.

## Stage 2: topic and script
- Score each topic 0–2 on 5 tests: (1) a paradox that sounds wrong in one line; (2) an everyday character (top
  student, smart friend, hard worker, saver); (3) a rule of school or society that money turns upside down; (4) it can be
  drawn as 8–14 literal pictures; (5) it ends in a short line people will repeat. Build only 8+/10.
- Script = the 9-beat shape in STYLE_BIBLE §8: 190–210 words, no question hook, no "how" opener, no call to action.
- **Gate 2:** 3 hook variants + 1 full script per chosen topic, ranked by agy and OpenRouter.

## Stage 3: voice
- Generate the approved script with the chosen voice (`tts_ts.py` → `.mp3` + `.words.json`). Check 2.9–3.0 words a
  second, pauses ≤ 0.9 s, first word at 0.0 s.
- **Gate 3:** 2–3 takes or voices to listen to.

## Stage 4: storyboard
- For each beat: the words, the literal picture, the props, what the camera does, and the scene change. Rendered as
  still frames at the key times.
- **Gate 4:** the storyboard sheet.

## Stage 5: animatic, then final render
- Fast low-res draft → agy review against the reference (`review_agy.sh OURS.mp4 BRIEF.txt OUT.md REF.mp4`) →
  fixes → final render at 1920×1080 (or 1080×1920), 60 fps.
- Sound: voice + music bed (~6 LU under) + SFX on every pop, tick, thud and whoosh, mastered to −15 LUFS.
- **Gate 5:** the draft; then the final, with title, caption and hashtags.

## Topic candidates (original, same engine)
1. "The kid who asked the most 'stupid' questions in class ends up the richest in the room." (school rewards silence,
   money rewards asking)
2. "The person who saves every dollar is usually the one who stays broke." (saving vs. owning; the counter goes up
   slowly vs. compounding)
3. "Your highest-paid hour will never come from your hardest-working hour." (effort vs. leverage; gears vs. paperclip,
   in our own drawing)
4. "Being good at your job is the fastest way to get stuck in it." (promotion paradox; staircase vs. ladder)
5. "The cheapest person you know pays the most for everything." (time and opportunity cost; a meter running)
6. "The quiet kid with a C average is building something you'll pay for." (grades vs. shipping; launch vs. plan)

Avoid: generic motivation lines with no character or picture. The channel's last 2 weeks dropped to a 69K median
on exactly those.
