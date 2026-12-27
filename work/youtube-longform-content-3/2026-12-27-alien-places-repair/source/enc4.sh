# final file under GitHub's 100 MB limit: two passes
V="-c:v libx264 -preset slow -tune animation -b:v 980k -maxrate 6M -bufsize 12M -pix_fmt yuv420p"
ffmpeg -v error -y -framerate 24 -i fr4/%05d.jpg $V -pass 1 -an -f null /dev/null
ffmpeg -v error -y -framerate 24 -i fr4/%05d.jpg -i m4.wav -t 673.25 $V -pass 2 -c:a aac -b:a 144k -movflags +faststart video-v4.mp4
echo ok > enc4.done
