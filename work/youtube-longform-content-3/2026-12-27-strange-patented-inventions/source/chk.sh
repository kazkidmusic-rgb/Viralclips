S=/tmp/claude-0/s/629162358882/scratchpad; cd $S/s600w; V=$1
for i in 0 1 2 3; do ../v/bin/python ../qar/style/playwright-qa/label_boxes.py $((i*3651)):$(((i+1)*3651)) box$i.json > lb$i.log 2>&1 & done; wait
cp $V thumbnail-v1.jpg qafiles/
(cd ../qar/style/playwright-qa; QA_DIR=$S/s600w/qafiles QA_BOXES=$S/s600w/box0.json,$S/s600w/box1.json,$S/s600w/box2.json,$S/s600w/box3.json QA_EVID=$S/s600w/evid PW_OUT=$S/s600w/qa timeout 900 node /opt/node-tools/node_modules/playwright/cli.js test -c . media.spec.js --trace off 2>&1 | tail -12)
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,nb_frames -of compact $V
ffmpeg -nostats -i $V -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0008:d=2.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)|^ +(I|LRA|Peak):"
