ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-3:LRA=9 -ar 48000 m.wav
ffmpeg -v error -y -framerate 24 -i fr/%04d.jpg -i m.wav -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -t 91 v.mp4
ffprobe -v error -show_entries format=duration,size -of csv v.mp4; ffmpeg -nostats -i v.mp4 -vf freezedetect=n=0.0005:d=0.25 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "freeze_|I:|Peak:"
