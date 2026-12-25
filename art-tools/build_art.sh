#!/bin/sh
# Regenerates every sprite and background into ../art (needs Python 3 + Pillow).
# Order matters: later scripts read sprites made by earlier ones.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=${1:-"$HERE/../art"}
mkdir -p "$OUT"
for s in make_art cats2 cats4 human human_walk house2 intro_art yard living kidsroom; do
  echo "== $s"
  python3 "$HERE/$s.py" "$OUT"
done
