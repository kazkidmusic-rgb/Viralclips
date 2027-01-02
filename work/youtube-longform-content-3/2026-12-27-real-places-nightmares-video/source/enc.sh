V="-c:v libx264 -preset slow -tune animation -b:v 1050k -maxrate 6M -bufsize 12M -pix_fmt yuv420p"
ffmpeg -v error -y -framerate 24 -i all/%05d.jpg $V -pass 1 -an -f null /dev/null
ffmpeg -v error -y -framerate 24 -i all/%05d.jpg -i m4.wav -t 659.25 $V -pass 2 -c:a aac -b:a 144k -movflags +faststart video-v1.mp4
echo ok > enc.done
