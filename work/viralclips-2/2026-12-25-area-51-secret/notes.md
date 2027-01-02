# The Real Secret of Area 51 (S-509)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 64 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-506.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

Aliens, the crashed UFO and the underground laboratory only show the stories people told. The script was checked against search
results from NBC News, the National Security Archive and CBS News. "More than half of UFO reports" is the CIA's own claim about the
late 1950s and most of the 1960s, and at least one UFO investigator disputes it; the script says "according to the CIA". The nine
cards (5 planes, 4 UFOs) are a sketch, not a count. The folder, papers and signs are invented drawings, not real documents. The
smiling man stands in the empty hangar for about 2 seconds.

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
