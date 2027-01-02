ffmpeg -v error -y -i mix4.wav -af loudnorm=I=-15:TP=-4:LRA=9 -ar 48000 m4.wav; ffmpeg -nostats -i m4.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:"
