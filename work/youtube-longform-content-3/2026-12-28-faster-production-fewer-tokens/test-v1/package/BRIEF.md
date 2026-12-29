# Make one short test piece

You finish a 79-second piece in the Top 10 Flipbook style: the opening, one countdown item (number 3, the Cardiff Giant) and the closing screen. The scenes, voice, music and photo are ready. Your job is to turn them into a finished, checked video. As with any first version, there can be mistakes in it. Find them and repair them.

Follow the one way of working you were given, `WAY-A.md` or `WAY-B.md`. Don't open the other one.

## Rules

- Work only in your own copy of this folder. Don't look for this material anywhere else, such as other folders, older versions, the pull request or the web. Say so in your report if you saw any of it by accident.
- No helper agents, and nothing gets published, posted or sent.
- The spoken words, the voice, the music, the photo and its credit stay as they are. You may change volume in `src/levels.json`.
- Change only what is wrong. Don't restyle what is fine.
- Nobody can listen here. Say what was measured, and never claim that someone listened.
- The newspapers stand still from about 0:37 to 0:43. That is how the approved piece was made, so leave it.

## Tools

Run everything from `src/` with `export VIDEO=test CRF=18 PARTS=../parts`, unless it says otherwise.

| What | How |
|---|---|
| Set up, once, before the clock starts | `bash setup.sh` in the main folder |
| Look at moments of the piece without making it | `bash st.sh q 5 12.5 30` makes `q.jpg` with those seconds |
| Mix the sound | `../venv/bin/python mix.py m.wav` (volume changes go in `levels.json`) |
| Make the whole video | `../venv/bin/python pieces.py make m.wav video-v1.mp4`. It keeps the scenes that didn't change |
| Make only some scenes again | `../venv/bin/python splice.py video-v1.mp4 m.wav video-v2.mp4 dug press`. It keeps the old sound, so use the line above after a sound change |
| See every step of a movement | `../venv/bin/python ../qa/motion.py video-v1.mp4 mo.jpg 7-9,20-21 0.2` |
| All measured checks | `bash qa.sh src/video-v1.mp4 src/thumbnail.jpg` in the main folder. Then look at the pictures `qa-out/dense*.jpg` |
| Note the time | `bash ../log.sh "what starts now"` |

The scenes are in `src/b1.py`, one function per scene. Times in the video are the times in the code plus 3.25 seconds.

## Done means

1. `checklist.md` is filled in for the exact file you hand over, with every measured check from `qa.sh`. Text is off the logo and inside the margins, nothing covers anything it shouldn't, decode errors are 0, and there are at most 3 flashes in any second.
2. Loudness is between -17 and -15 LUFS, the peak is at or below -2 dBFS, and the volume makes no sudden jumps.
3. The folder `out/` holds `video.mp4`, `check.md`, `faults.md`, `times.tsv` and `report.md`.

`faults.md` is a table: time, what was wrong, what you changed, when you found it (before or after the first export) and the version that fixes it.
`report.md` says the number of full exports, scenes made again, calls to `qa.sh`, anything you couldn't check, and the SHA-256 of `video.mp4`.

When you are done, say "First version done" and stop. You will then get one correction request. Handle it the same way, update all five files, and say "Correction done".
