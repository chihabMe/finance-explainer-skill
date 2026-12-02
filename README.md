# tiktok-finance

Faceless finance/mindset videos in the visual style of @cryothum (study phase, 1 Dec 2026).

- `PLAYBOOK.md`: the recipe for the current quality bar (ep02 draft 4) and the 9:16 vertical workflow. Start here.
- `episodes/ep02-hardest-worker/`: the template episode (16:9 `video/`, 9:16 `video_v/`).
- `STYLE_BIBLE.md`: the measured look, motion, hook, voice, sound and script shape.
- `BUILD_PLAN.md`: staged pipeline with review gates and topic candidates.
- `TOOLS.md`: the tool stack and why (HyperFrames, not Blender).
- `research/cryothum-2026-12-01/`
  - `videos/`: the top 3 videos, 1080p60 (study only, never reuse)
  - `sheets/`: contact sheets (`vN_hook_*` = 0.1 s steps over the first 5 s, `vN_1fps_*` = whole video)
  - `shotlogs/`: shot-by-shot motion, look, sound and hook notes per video (agy, checked against the sheets)
  - `asr/`: voice and music stems, `vN.words.json` word timings, `vN.stats.json` pace, loudness and pitch, `music_id.json`
  - `voices/ranking.json`: ElevenLabs library voices ranked by closeness to their narrator
  - `raw/profile_latest.json`: today's scrape of all 39 channel videos
- `tools/`: `run_actor.py` (Apify), `contact_sheet.py`, `frame_stats.py`, `audio_study.py`, `el_voice_scan.py`, `voice_rank.py`
