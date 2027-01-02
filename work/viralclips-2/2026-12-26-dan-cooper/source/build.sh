# sound + film + checks, run from the project folder: bash src/build.sh <name>
V=../v/bin/python
{ $V src/sound.py && ffmpeg -v error -y -i out/mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 out/master.wav && ffmpeg -v error -y -i out/master.wav -ac 1 -ar 16000 out/chk.wav; } > out/sound.log 2>&1 &
node src/render.js > out/render.log 2>&1 & wait
ffmpeg -v error -y -framerate 24 -i out/fr/%04d.jpg -i out/master.wav -c:v libx264 -preset faster -crf 31 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out/$1.mp4
{ $V ../kit/asr.py > out/heard.txt; $V ../kit/check.py > out/words.log; } 2>&1 &
ffmpeg -hide_banner -nostats -i out/$1.mp4 -vf "scale=540:-1,freezedetect=n=0.0005:d=0.4" -af ebur128=peak=true -f null - 2>&1 | grep -E 'freeze_start|^ +(I|Peak):' > out/film.log &
ffmpeg -v error -y -framerate 24 -i out/fr/%04d.jpg -vf "select='not(mod(n,40))',scale=200:-1,tile=14x4" -fps_mode vfr -frames:v 1 out/sheet.jpg & wait
cat out/sound.log out/render.log out/words.log out/film.log; ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of compact out/$1.mp4
