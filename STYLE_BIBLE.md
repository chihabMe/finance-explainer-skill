# Style bible: the @cryothum look, measured

Study date: 1 Dec 2026. Source: the channel's top 3 videos, downloaded at 1920×1080 / 60 fps.
Evidence is in `research/cryothum-2026-12-01/`:
- `sheets/`: labelled contact sheets. Hook sheets show every 0.1 s of the first 5 s; the rest show 1 frame per second.
- `shotlogs/`: shot-by-shot motion logs written by agy (Gemini 4 Neon) and checked against the sheets.
- `asr/`: voice and music stems, word timings, and audio stats.
- `raw/profile_latest.json`: today's scrape of all 39 videos.

Our videos copy the **style**. Topics, scripts, drawings and music are our own.

| # | Video | Views | Saves | Length | Music |
|---|---|---|---|---|---|
| v1 | "Student who fails the most…" | 4.2M | 70K | 67 s | "All on you" (Marqeec) |
| v2 | "The more you chase money…" | 2.8M | 156K (5.6%) | 74 s | "Meaningful Love" (ambient piano version) |
| v3 | "The smartest person you know is probably broke…" | 2.3M | 49K | 68 s | "All on you" (Marqeec) |

Channel as a whole: 39 videos in 40 days (first 22 Oct). Median 319K views, 67% of videos pass 100K, 5 pass 1M,
median save rate 4.2%. All videos are 49–82 s (median 67 s), landscape, posted daily around 16:00–19:00 UTC.
**Warning:** the median for 17 Nov–1 Dec fell to 69K. The newer topics are generic motivation ("Fail more. Win later",
"Nobody is coming to save you"). The early winners were concrete paradoxes built around a character.

---

## 1. Format
- **16:9, 1920×1080, 60 fps** (plus a 9:16 1080×1920 cut, see `PLAYBOOK.md` §8). TikTok shows it letterboxed in a vertical feed. The black background blends into
  TikTok's black bars, so the frame looks bigger than it is.
- **One continuous shot.** Cut detection found **zero hard cuts** in v1 and v3, and one flash cut in v2 at 3.1 s.
  Every scene change is a camera move (whip pan, push in, pull out or slide), an object that carries over into the next
  scene, or a morph or dissolve.
- ~~No captions.~~ **Changed 2026-12-03 (our analytics: 8.6 s average watch):** our videos now use big word-by-word
  captions in the middle of the screen, plus the labels and pills. See `HOOKS_AND_RETENTION.md` §0. (The reference
  channel uses none; that was measured from them, not from us.)
- The voice starts at **0.00 s** and ends at the **last frame**. No intro, no outro, no logo, no call to action.

## 2. Color and light (sampled from full-res frames)
- **Fully grayscale.** Measured chroma (difference between color channels) is 0 in every sampled frame. No accent
  color anywhere.
- Frame edges are **#000000**, darkened further by a soft vignette in v1 and v3. The center falls off to #151515–#2b2b2b
  around spotlights. In v2 the background is pure #000 throughout.
- Brightness carries the meaning:
  - Pure white with glow (#FFFFFF): the hero, truth, progress, money, lessons.
  - Matte mid-grey (#777–#999), no glow: the crowd, the A+ student, failures, "most people".
  - Dark cards: fill #101010–#1A1A1A with a thin light-grey outline.
- **Glow:** a soft wide Gaussian bloom behind every white element. It flares on key moments, then settles to a steady
  halo.
- **Spotlight:** a vertical cone of light from the top edge onto the hero, ending in a **dashed floor ellipse**.
  This is the signature: v1 has it in almost every shot, v3 in some.
- **Background layers:** a faint even **dot grid** (v1, v3), **large blurred bokeh circles** drifting slowly
  (v1), and very fine grain to stop gradients from banding.

## 3. Shapes and characters
- **Figure ("pawn"):** a solid circle head with a small gap above a rounded capsule/dome body with a flat base.
  No face, neck or legs. Arms are one rounded pill each, used only when the pose needs one (point, raise, cheer,
  pedal, hand up).
- **Hero:** pure white, glowing, under the spotlight. **Others:** grey, no glow.
- **Identity comes from one prop:** a graduation cap (the student), a blindfold (guessers), a ponytail (a parent).
- **Lines:** thin monoline at 1.5–2.5 px (v3 runs a little thicker, 2.5–3.5 px). Rounded caps, joins and corners.
  **Dashed lines** mean something secondary or hidden: floors, orbits, trails, empty slots, dividers.
  "X", "?" and checkmarks use thicker 3–4 px strokes.
- **Floor:** a thin horizontal baseline, solid or dashed, about 85–90% down the frame, keeps the world continuous.
- **Props are outline icons** (Lucide/Phosphor style): brain, wallet, laptop, report card, scoreboard (7-segment
  digits), maze, puzzle, gauge, conveyor machine with gears, door, chalkboard, rocket, iceberg, scale, Venn circles,
  mind-map nodes, bar chart, J-curve.

## 4. Type
- One geometric sans-serif (Inter, Plus Jakarta or Montserrat style). We will use **Inter**, which is already
  installed at `/usr/share/fonts/inter/Inter.ttc`.
- **Hero numbers** (`$9,084`, `IQ 160`, `$1,000,000`, `10`): Black/ExtraBold, tight letter spacing, tabular figures,
  white with glow, above or beside the main graphic.
- **Pill callouts** (`FAILS THE MOST`, `SMARTEST`, `BROKE`, `THE RULES REVERSE`, `FAIL FORWARD`): ALL CAPS, Bold,
  +0.06–0.1em spacing, **black text in a solid white rounded pill** with glow. They pop in on the exact spoken phrase
  and sit in the top-center zone (12–18% from the top) or right beside their object.
- **Small labels** (`FAILS: 0`, `MISTAKES: 2`, `IN SCHOOL`, `PLACE: 5`, `DEAD ENDS: 6`): ALL CAPS, Medium,
  +0.15em spacing, light grey, small, centered under or over their object. These **counters tick** live.
- Rare large headlines (`WEALTH ≠ WANTING`, `THEY CALL IT LUCK`): wide-spaced capitals, no pill, used for the
  final idea.
- Text never sits in a caption band. It always belongs to an object.

## 5. Motion rules
- **Pace:** a new full scene every ~4–5 s (14–16 per video; our best build, ep02 draft 4, uses ~20 scenes of 2.4–4.5 s, see `PLAYBOOK.md`) and a **new visual event every ~1.2–1.7 s**
  (40–55 per video). Measured: **no frame is ever still** in v1 or v3 (0% of half-second steps without change).
- **Entrances:** fade + slide 4–8 px + scale 85→100% in **0.15–0.35 s**, cubic or expo ease-out. Grids and rows
  stagger in 50–100 ms per item. Cards drop in from the top or right with a slight tilt and motion blur.
- **Overshoot** (5–10% spring) only on impacts: pills, X stamps, STOP sign, hero hops, the final reveal.
- **Linear** motion only for machines: gears, conveyor, orb moving through a maze, darts.
- **Idle life:** bokeh drifts, floating items bob on a slow sine wave, dashed rings rotate, the hero shifts its
  weight, and the camera keeps a slow 2–3% push-in or drift.
- **Counters:** money counts up smoothly and fast, tied to the action (+$300K/s during the staircase hook).
  Whole-number counters step by 1 per event with a small scale bump and brightness flash.
- **Scene changes (0.25–0.5 s):** whip pan with horizontal motion blur; zoom through an object (the "i" card);
  carry-over (the F card and price tag survive into the next scene); a board drops in from the top; or a
  blur-to-focus cross-dissolve.
- **Each phrase is drawn literally.** "Falling behind" makes the hero slide to last place. "When you stop" brings up a
  STOP sign on that exact word. "Turns into information" sends info cards out of a machine. Visuals are timed to the
  **word**, not the sentence.

## 6. The hook (first 3 s)
- **Our hooks are always "poor man vs rich man"** and the first 3 s change picture on every phrase (`HOOKS_AND_RETENTION.md` §0, rules 1 and 4). The notes below describe the reference channel.
- **Frame 0 is already moving, mid-action, and already shows the answer to the hook as a picture.**
  - v1: an A+ student stuck on `FAILS: 0` next to a glowing hero climbing stairs made of F cards; `$0 → $918K`
    counting fast; the pill swaps `FAILS THE MOST` → `MAKES THE MOST MONEY`.
  - v2: speed lines as a figure chases a spinning $ coin. At 1.7 s the coin bursts into tangled orbiting coins, then
    snaps to a clean blueprint coin with `HOW IS IT MADE?`.
  - v3: a brain with `IQ 60 → 160` counting, `SMARTEST` + `A+` + `1ST` pills, then a slide reveals a wallet with a moth,
    `BROKE`, `$0`.
- Two opposite things side by side (smart vs. broke, fails vs. rich) plus **a big number that's moving**. It makes
  sense with the sound off within 0.5 s.

## 7. Narration and sound (measured)
| | v1 | v2 | v3 | Target for us |
|---|---|---|---|---|
| Words | 195 | 209 | 204 | 190–210 |
| Words per second | 2.95 | 2.87 | 3.01 | 2.9–3.0 |
| First word | 0.00 s | 0.00 s | 0.00 s | 0.00 s |
| Pauses > 0.4 s | 9 | 9 | 9 | ~9, only at sentence ends |
| Longest pause | 0.60 s | 0.90 s | 0.84 s | ≤ 0.9 s |
| Voice pitch (median F0) | 194 Hz | 188 Hz | 208 Hz | lower female, 185–210 Hz |
| Mix loudness | −15.3 LUFS | −17.6 | −16.4 | −15 to −16 LUFS |
| Voice stem vs. music+SFX stem | −13.4 / −19.3 | −15.9 / −20.5 | −14.3 / −20.7 | music bed ~6 LU under voice |

- **Voice:** an AI-sounding adult **female** narrator with a neutral American accent. Calm, composed, quietly sure of
  herself, like an essay being read. Never hyped. The second-most-liked comment overall is "What ai voice is this?"
  (2.4K likes). People notice the voice and like it.
- **Music:** a warm, mid-tempo chill or lo-fi electronic bed with Rhodes/piano and soft drums, steady all the way
  through. Theirs comes from TikTok's music library. **We use our own** (ElevenLabs Music or a royalty-free track),
  or pick a similar track from TikTok's Commercial Music Library at upload time.
- **SFX:** quiet, crisp UI and foley sounds on almost every visual event: pops on pills, ticks on counters, soft thuds
  on drops and stamps, whooshes on camera moves, a chime or swell on the payoff. Never loud or meme-like. Full
  timestamped lists are in `shotlogs/`.

## 8. Script shape (all 3 follow it)
Hook scoring, a hook bank and the retention timing (open loops, re-hooks, swipe test) are in `HOOKS_AND_RETENTION.md`.

| Beat | Time | Job | v1 example |
|---|---|---|---|
| 1. Paradox hook | 0–3.5 s | A claim that sounds wrong; no question, no "how" | "Student who fails the most will end up making the most money." |
| 2. Common belief | 3.5–7 s | "Most people believe…" | "…failing means falling behind." |
| 3. Grant it | 7–11 s | Where the belief is true (school) | "In school that was actually true…" |
| 4. Reversal | 11–14 s | "But… the rules quietly reverse." | |
| 5. New rule | 14–25 s | 2–3 short lines explaining the real rule | "Nobody is counting your mistakes…" |
| 6. Concrete story | 25–38 s | "Imagine someone…" / "the smartest kid from your school": 3 attempts or 20 years later | product 1, 2, 3 |
| 7. Principle line | 38–46 s | One line that sums it up and that people repeat (often becomes **the post caption**) | "Failure is only expensive when you stop." |
| 8. Number contrast | 46–59 s | Hero vs. the other person in numbers | "Failed 10 times = 10 lessons vs 0" |
| 9. Mirror close | 59–end | Flips the opening and ends on the last frame with a reveal | "…the price of finding out what's right." |

- **Topic engine:** an everyday character (top student, smartest kid, money chaser) + a rule of school or society
  that money turns upside down. "School vs. money" appears in 2 of the top 3 and in their 364K video "School called it
  cheating".
- **Caption:** one short contrast line, not the hook ("School rewards knowing, Money rewards trying."), plus 5
  hashtags from #mindset #money #success #business #rich.
