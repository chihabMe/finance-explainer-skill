# Tools for the @cryothum-style finance videos

Short answer: **no Blender, and no Three.js as the main engine.** The style is flat 2D vector art with glow, drawn
in one continuous camera move. That is web motion graphics, so the main engine is **HyperFrames**
(HTML + SVG + GSAP rendered to MP4, frame-exact). Blender only pays off for real 3D: models, light, physics. None of
the top 3 videos uses any.

## Stack per job
| Job | Tool | Status | Why this one |
|---|---|---|---|
| Animation + render | **HyperFrames** (`npx hyperframes`, Apache-2.0, HeyGen) | Skills installed; already used in `tiktok-videos/episodes/surv01-car-sinking/video` | HTML/SVG/GSAP fits thin vector lines, pills, counters and camera moves. Deterministic frame-by-frame render, and the agent-friendly workflow is built in. Free for commercial use. |
| Alternatives considered | Remotion (React; needs a paid company licence for teams), Motion Canvas (MIT, great for vector explainers, weaker agent tooling) | not needed | HyperFrames already works here and its licence is simpler. |
| One long camera move | A single "world" canvas in HyperFrames with a GSAP-driven camera group (translate/scale) | to build | Matches their zero-cut style: scenes sit side by side on one big plane and the camera travels between them. |
| Glow / bloom / spotlight / bokeh / grain | SVG filters (`feGaussianBlur` + merge), CSS `filter: drop-shadow`, radial gradients, a canvas noise layer | built-in | Their glow is a 2D bloom, so no 3D renderer is needed. |
| 3D (optional) | Three.js inside HyperFrames, only if a scene ever needs depth (e.g. a 3D coin flip) | available | Not used in their top 3. |
| Icons and props | **Lucide** (ISC) + **Phosphor** (MIT) outline icons, plus our own SVG pawn figures and props | to download (npm) | Same thin rounded-outline look as theirs. |
| Font | **Inter** (OFL) | installed: `/usr/share/fonts/inter/Inter.ttc` | Matches their geometric sans. |
| Voice | **ElevenLabs** TTS with timestamps (`SOUND_KEY`), `tiktok-videos/rich-tricks/tts_ts.py` | key works (scoped key, can't read its own credit balance) | Word times drive every animation cue. The old `ELEVEN_LABS` key in `~/.env` is **invalid**. |
| Voice choice | `tools/el_voice_scan.py` (free library scan, female narrators) + `tools/voice_rank.py` (speaker-embedding closeness to their stem) | done, see `research/.../voices/ranking.json` | A shortlist of library voices only. We don't clone their voice. |
| Free voice fallback | OpenRouter `fish-audio/s2.1-pro-free` (non-commercial terms) | available | Only for drafts. |
| SFX | ElevenLabs Sound Effects API, or CC0 packs (Kenney UI audio, Freesound CC0) | to fetch | Soft pops, ticks, thuds, whooshes, chimes. |
| Music | ElevenLabs Music (commercial use on paid plans), or TikTok's in-app Commercial Music Library at upload | choose at the gate | Their tracks ("All on you" by Marqeec; "Meaningful Love") come from TikTok's library. Don't rip them. |
| Scripts / hooks | OpenRouter (`OPENROUTER_API_KEY`) to draft and score hooks; `rich-tricks/SCRIPT_METHOD.md` scoring | available | |
| Mixing / mastering | ffmpeg (`loudnorm` to −15 LUFS), `rich-tricks/mix.py` | installed | Match their −15 to −16 LUFS and a music bed ~6 LU under the voice. |
| Review | **agy** `--model gemini-4-neon-high` (old `gemini-3.8-flash-high` no longer exists), `rich-tricks/review_agy.sh` with the reference video | works | Watches our draft side by side with their video. |
| Study tools | `~/.venvs/vidstudy`: Demucs (stems), faster-whisper small.en (`~/.cache/whisper-small.en`), librosa, pyloudnorm; ffmpeg scene detect; Shazam (`tiktok-videos/tools/.venv-shazam`) | installed today | Use the same pipeline to study any future reference. |
| Research data | Apify `clockworks~free-tiktok-scraper` via `tools/run_actor.py` (APIFY_9 worked today) | works | |

## To install when building starts
```bash
npm i -D lucide-static @phosphor-icons/core
```
HyperFrames runs through `npx hyperframes` (no global install). The project is set up with `npx hyperframes init`.
