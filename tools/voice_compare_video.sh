#!/usr/bin/env bash
# Build a labelled comparison: the reference clip with its own voice, then the same footage + its music/SFX stem
# with each of our voice samples (normalised to the reference voice loudness).
# usage: bash tools/voice_compare_video.sh REF.mp4 NO_VOCALS.wav OUT.mp4 SECONDS LUFS name1.mp3 [name2.mp3 ...]
set -euo pipefail
V="$1"; M="$2"; OUT="$3"; T="$4"; L="$5"; shift 5
F=/usr/share/fonts/inter/Inter.ttc
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
lab() { printf "drawtext=fontfile=%s:text='%s':fontsize=46:fontcolor=black:box=1:boxcolor=white@0.95:boxborderw=18:x=60:y=60" "$F" "$1"; }
ffmpeg -v error -y -t "$T" -i "$V" -vf "fps=30,$(lab 'ORIGINAL - cryothum')" -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 160k -ar 44100 -ac 2 "$W/s0.mp4"
echo "file '$W/s0.mp4'" > "$W/list.txt"
i=1
for f in "$@"; do
  n=$(basename "$f" .mp3 | tr a-z A-Z)
  ffmpeg -v error -y -t "$T" -i "$V" -t "$T" -i "$M" -i "$f" -filter_complex \
    "[2:a]loudnorm=I=$L:TP=-1.5:LRA=7,aresample=44100,adelay=60|60[v];[1:a]aresample=44100[m];[m][v]amix=inputs=2:duration=first:normalize=0[a];[0:v]fps=30,$(lab "OUR VOICE - $n")[vv]" \
    -map "[vv]" -map "[a]" -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 160k -ar 44100 -ac 2 "$W/s$i.mp4"
  # match this part's whole-mix loudness to the original part (measure, then apply the difference as gain)
  ref=$(ffmpeg -v info -i "$W/s0.mp4" -af ebur128=framelog=quiet -f null - 2>&1 | awk '/^ +I:/{v=$2} END{print v}')
  cur=$(ffmpeg -v info -i "$W/s$i.mp4" -af ebur128=framelog=quiet -f null - 2>&1 | awk '/^ +I:/{v=$2} END{print v}')
  g=$(python3 -c "print(round($ref-($cur),2))")
  ffmpeg -v error -y -i "$W/s$i.mp4" -c:v copy -af "volume=${g}dB,alimiter=limit=0.95" -c:a aac -b:a 160k -ar 44100 -ac 2 "$W/g$i.mp4"
  echo "file '$W/g$i.mp4'" >> "$W/list.txt"; echo "$n: ${g} dB"; i=$((i+1))
done
ffmpeg -v error -y -f concat -safe 0 -i "$W/list.txt" -c copy "$OUT"
echo "wrote $OUT"
