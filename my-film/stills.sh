#!/bin/bash
# bash my-film/stills.sh out/name.jpg cols scale "Comp frame" ... : picked frames in one picture. FRESH=1 bundles first.
cd "$(dirname "$0")" || exit 1; o=$1; c=$2; z=$3; shift 3; mkdir -p out; B=$(find /opt/pw-browsers -type f -name chrome-headless-shell | head -1); d=$(mktemp -d); i=0
[ -e out/bundle/index.html ] || { rm -rf out/bundle; FRESH=1; } # a bundle cut off half way blocks the next one
[ -z "$FRESH" ] || npx remotion bundle src/index.ts --out-dir out/bundle --log=error 2>&1 | grep -i error
for a in "$@"; do set -- $a; npx remotion still out/bundle "$1" "$d/$(printf %02d $i).jpg" --frame="$2" --scale="$z" --image-format=jpeg --log=error --browser-executable="$B" >/dev/null 2>&1 & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
[ "$(ls "$d" | wc -l)" = "$i" ] || echo "MISSING FRAMES: $(ls "$d" | wc -l) of $i"
ffmpeg -y -loglevel error -framerate 1 -i "$d/%02d.jpg" -vf "tile=${c}x$(( (i+c-1)/c ))" -frames:v 1 "$o" && echo "ok $o"; rm -r "$d"
