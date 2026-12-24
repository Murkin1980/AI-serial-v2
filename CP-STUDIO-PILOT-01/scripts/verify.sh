#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
test -f storyboard/shot-manifest.json
test -f director-log/E01-S006-director-log.md
test -f artifacts/E01-S006-storyboard-animatic.mp4
ffprobe -v error -show_entries format=duration,size -of json artifacts/E01-S006-storyboard-animatic.mp4 > metadata/ffprobe.json
sha256sum storyboard/shot-manifest.json director-log/E01-S006-director-log.md artifacts/E01-S006-storyboard-animatic.mp4 > metadata/SHA256SUMS.txt
test "$(ffprobe -v error -show_entries format=duration -of csv=p=0 artifacts/E01-S006-storyboard-animatic.mp4 | cut -d. -f1)" -ge 9
echo "VERIFY PASS: manifest, director log and playable MP4 present"
