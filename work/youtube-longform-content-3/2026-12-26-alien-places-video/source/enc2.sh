# final file under GitHub's 100 MB limit: two passes
V="-c:v libx264 -preset slow -tune animation -b:v 990k -maxrate 6M -bufsize 12M -pix_fmt yuv420p"
ffmpeg -v error -y -framerate 24 -i fr2/%05d.jpg $V -pass 1 -an -f null /dev/null
ffmpeg -v error -y -framerate 24 -i fr2/%05d.jpg -i m2.wav -t 661.5 $V -pass 2 -af alimiter=limit=0.7:level=0 -c:a aac -b:a 144k -movflags +faststart video-v1.mp4
echo ok > enc2.done
