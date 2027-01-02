cd /tmp/claude-0/s/629162358882/scratchpad/s10
for s in "comic 1.5" "clay .75" "paper .75" "felt .75" "blocks .75" "glow .75" "film .75" "doc .75"; do set -- $s; b/bin/python -W ignore bl.py $1 0:96 $2 2>&1 | grep -E "^F|Error|line" > q_$1.log; touch done_$1; done
