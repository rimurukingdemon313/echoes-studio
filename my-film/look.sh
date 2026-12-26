#!/bin/sh
# Look at a film before publishing it: 24 evenly spread frames on one sheet, out/<Composition>.jpg
#   sh look.sh Emu          sh look.sh Emu-short
set -e
cd "$(dirname "$0")"; mkdir -p out
B=$(find /opt/pw-browsers -type f -name "chrome-headless-shell" 2>/dev/null | head -1)
[ -d node_modules ] || npm ci --no-audit --no-fund
npx tsc -p . && npx remotion bundle src/index.ts --out-dir "out/bundle" --log=error
D=$(mktemp -d "${TMPDIR:-/tmp}/lookXXXXXX"); N=$(npx remotion compositions out/bundle ${B:+--browser-executable=$B} | awk -v c="$1" '$1==c{print $4}')
[ -n "$N" ] || { echo "no composition called $1 in src/Root.tsx"; exit 1; }
npx remotion render out/bundle "$1" "$D" --sequence --image-format=jpeg --scale=0.5 --every-nth-frame=$((N / 24 + 1)) --muted --log=error ${B:+--browser-executable=$B}
ffmpeg -y -loglevel error -framerate 1 -pattern_type glob -i "$D/*.jpeg" -vf "scale=iw*0.6:-1,tile=6x4" -frames:v 1 "out/$1.jpg" && echo "out/$1.jpg, $N frames"
