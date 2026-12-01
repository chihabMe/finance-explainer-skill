#!/usr/bin/env bash
# Video review by agy (Antigravity, newest Gemini model): it watches our video (and optionally the reference video)
# and lists problems + ways to get more views. agy may only read the files; it must not run commands or edit files.
#   bash rich-tricks/review_agy.sh OURS.mp4 BRIEF.txt OUT.md [REFERENCE.mp4]
set -euo pipefail
AGY_BIN="$(command -v "${AGY_BIN:-agy}")"
OURS="$(realpath "$1")"; BRIEF="$(cat "$2")"; OUT="$(realpath -m "$3")"; REF="${4:+$(realpath "$4")}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OURS" | cut -d. -f1)
REFTXT=""
[ -n "$REF" ] && REFTXT="REFERENCE VIDEO (a competitor video we are learning the style from, 4.2M views on TikTok): $REF . Watch it first."
PROMPT="You are a senior short-form video editor and motion designer reviewing a TikTok draft. Do NOT run any shell/terminal commands and do NOT create or edit any files; only open the video file(s) with your file-reading tool and reply in text.

$REFTXT
OUR VIDEO: $OURS (${dur} s, 1920x1080, 60 fps).

STYLE: faceless money-mindset explainers, 16:9: pure black + faint dot grid, glowing white vector figures (round head over a capsule body, no face), a spotlight cone with a dashed floor ring on the hero, grey figures for everyone else, white pill callouts with black text, big glowing money counters, small wide-spaced labels, thin outline cards and icons, one continuous camera with whip pans, strictly black and white.

$BRIEF

YOUR JOB:
1. List every visual problem with a timestamp: framing, lighting, glow/bloom, line quality, reflections, readability of text, timing of graphics vs the words, motion that feels stiff, jitter, popping, empty or dead moments, anything that looks cheap compared with the reference.
2. Judge the HOOK (first 3 seconds) for TikTok retention: would a scrolling viewer stop? What exactly should change?
3. Judge pacing: how often something new happens; where attention would drop.
4. Give the 10 most important fixes, ranked by impact on views and watch time, each concrete enough to implement (what, where, when).
Be blunt and specific. Plain text, no preamble."
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT; cd "$T"
timeout 1200 "$AGY_BIN" --model "${AGY_MODEL:-gemini-4-hydrogen-high}" --sandbox --mode accept-edits --print-timeout 1180s -p "$PROMPT" > "$OUT" 2>&1
echo "review: $OUT ($(wc -l < "$OUT") lines)"
