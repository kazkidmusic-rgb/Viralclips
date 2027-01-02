# Are We Inside a Computer? (S-511)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 63 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-506.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The idea is Nick Bostrom's 2003 paper "Are You Living in a Computer Simulation?"; the title on the drawn page is the real one, the
rest is only lines. The philosopher is not shown. The script was checked against search results from simulation-argument.com and the
Oxford Martin School. "1 real, 19 simulated" is only an example. The smiling man stands at the right, next to the simulated people,
for about 2 seconds.

## Where everything comes from

- **Drawings, music and sound effects:** made for this video, by code. No stock pictures, samples or recordings.
- **Melody:** written for this video and played by code.
- **Voice:** computer voice Kokoro 82M v1.0, `af_heart`, with the demo video's settings. Apache 2.0 licence (commercial
  use allowed).
- **Lettering:** Patrick Hand and Gochi Hand, SIL Open Font License 1.1.

## Making it again

Put `source/` in a folder `src/` with an empty `out/` beside it, and the Kokoro files in `../m/` as `k.onnx` and `v.bin`.
Run `voice.py ../m`, `timing.py`, `sound.py` and `render.js` (needs Playwright). Join `out/fr/%04d.jpg` (24 fps) and
`out/mix.wav` with ffmpeg, at -15 LUFS.
