#!/bin/bash
# once, before the clock starts: bash setup.sh
set -e; cd "$(dirname "$0")"
command -v ffmpeg >/dev/null && command -v montage >/dev/null || { apt-get update -q >/dev/null; apt-get install -yq ffmpeg imagemagick gcc >/dev/null; }
python3 -m venv venv; venv/bin/pip -q install skia-python==144.1 numpy scipy soundfile pillow
gcc -O2 -o flash/flash flash/flash.c -lm
(cd src && venv=1 VIDEO=test ../venv/bin/python -c "import run;print(len(run.NAME),'scenes,',round(run.END+3.25,2),'s: ready')")
