#!/usr/bin/env bash
# Pre-render hook: pull 4 evenly spaced frames from each saved recipe video into .work/frames/.
# Uses saved files only (no model calls).
set -euo pipefail
out="$WORK_DIR/frames"; mkdir -p "$out"
for spec in "day-04-animal-dance:dance-final-pro" "day-04-animal-dance:dance-draft-fast" "day-05-leftovers-escape:leftovers-heist"; do
  day="${spec%%:*}"; name="${spec##*:}"; src="$REPO_ROOT/recipes/$day/output/$name.mp4"
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src")
  for i in 1 2 3 4; do
    t=$(python3 -c "print(round($dur*($i-0.5)/4,2))")
    ffmpeg -v error -y -ss "$t" -i "$src" -frames:v 1 -vf scale=1280:-2 -q:v 3 "$out/$name-$i.jpg"
  done
done
echo "frames → $out"
