#!/bin/bash
# bash my-film/sheets.sh "Comp frames" ... : bundles once, then 24 frames of each onto one sheet, out/<Comp>.jpg
cd "$(dirname "$0")" || exit 1; mkdir -p out
B=$(find /opt/pw-browsers -type f -name chrome-headless-shell | head -1)
[ -n "$SKIP" ] || npx remotion bundle src/index.ts --out-dir out/bundle --log=error 2>&1 | grep -i error
one(){ set -- $1; D=$(mktemp -d /tmp/lookXXXXXX); timeout 80 npx remotion render out/bundle "$1" "$D" --sequence --image-format=jpeg --scale=0.4 --every-nth-frame=$(($2 / 24 + 1)) --muted --concurrency=2 --log=error --browser-executable="$B" 2>&1 | grep -viE "memory|docker" | head -5
W=170; case "$1" in *short*|*Mini*) ;; *) W=340;; esac; ffmpeg -y -loglevel error -framerate 1 -pattern_type glob -i "$D/*.jpeg" -vf "scale=$W:-1,tile=6x4" -frames:v 1 "out/$1.jpg" && echo "ok $1"; }
for a in "$@"; do one "$a" & done; wait
