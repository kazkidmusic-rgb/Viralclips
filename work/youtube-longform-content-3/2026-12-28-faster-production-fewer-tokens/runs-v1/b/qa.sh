#!/bin/bash
# bash qa.sh src/video.mp4 src/thumbnail.jpg : every measured check of one export; pictures to look at in qa-out/
cd "$(dirname "$0")"; V=$(realpath "$1"); T=$(realpath "$2"); PY=$PWD/venv/bin/python; R=$PWD; O=$R/qa-out; rm -rf "$O"; mkdir -p "$O/in" "$O/ev"
export VIDEO=test; cd src; N=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$V"); echo "frames $N, decode errors $(ffmpeg -v error -i "$V" -f null - 2>&1 | wc -l)"
$PY ../qa/label_boxes.py 0:$((N-78)) "$O/box.json"; cp "$V" "$O/in/video-v1.mp4"; cp "$T" "$O/in/thumbnail-v1.jpg"
PWT=$(node -p "require.resolve('playwright/package.json')" 2>/dev/null || echo /opt/node-tools/node_modules/playwright/package.json); (cd ../qa; NODE_PATH=$(dirname $(dirname $PWT)) QA_DIR=$O/in QA_BOXES=$O/box.json QA_EVID=$O/ev PW_OUT=$O/pw node $(dirname $PWT)/cli.js test -c . media.spec.js --trace off 2>&1 | tail -8)
ffmpeg -nostats -i "$V" -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0008:d=2.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)|^ +(I|LRA|Peak):"
$PY ../qa/check_video.py "$V" vo.json "$O/box.json"
$PY ../flash/fast.py "$V" 1920 "$O/flash.json"; cat "$O/flash.json"; echo
$PY ../qa/dense.py "$V" 0.5 "$O/dense"; echo QA-DONE
