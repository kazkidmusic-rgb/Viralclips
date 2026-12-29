#!/bin/bash
# bash qa.sh src/video.mp4 src/thumbnail.jpg : every measured check of one export, side by side; exit 1 if one of them fails
cd "$(dirname "$0")" && exec python3 qa.py "$@"
