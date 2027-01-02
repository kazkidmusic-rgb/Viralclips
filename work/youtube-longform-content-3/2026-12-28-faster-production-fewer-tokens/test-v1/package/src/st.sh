# st.sh out t1 t2 ... : stills at video times
o=$1;shift;rm -f stt/*.jpg;mkdir -p stt;L=$(python3 -c "import sys;print(','.join(str(float(x)-3.25) for x in sys.argv[1:])+',0')" $@)
../venv/bin/python run.py "$L" stt 2>&1 | grep -v ontc;rm -f stt/00000.jpg;montage -label '%f' stt/*.jpg -tile 4x -geometry 640x360+4+4 $o.jpg
