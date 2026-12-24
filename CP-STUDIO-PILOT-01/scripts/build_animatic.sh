#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/artifacts"
TMP="$OUT/frames"
mkdir -p "$TMP"
rm -f "$TMP"/*.png "$OUT/E01-S006-storyboard-animatic.mp4"
index=0
for shot in SH01 SH02 SH03 SH04 SH05; do
  index=$((index+1))
  sed "s/SHOT_PLACEHOLDER/$shot/" "$ROOT/storyboard/panel.svg" > "$TMP/panel-$index.svg"
  ffmpeg -hide_banner -loglevel error -y -i "$TMP/panel-$index.svg" -frames:v 1 "$TMP/panel-$index.png"
done
ffmpeg -hide_banner -loglevel error -y \
  -framerate 1/2 -i "$TMP/panel-%d.png" \
  -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=11151c,format=yuv420p" \
  -r 25 -c:v libx264 -movflags +faststart "$OUT/E01-S006-storyboard-animatic.mp4"
rm -rf "$TMP"
echo "built $OUT/E01-S006-storyboard-animatic.mp4"
