# The Jam You Didn't Choose (S-506)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 60.4 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-502.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

It is a real experiment: "Magic at the marketplace: Choice blindness for the taste of jam and the smell of tea" (Hall and
others, 2010). The script was checked against search results from PubMed and the British Psychological Society. The jar with a
lid at both ends, divided in the middle, is how the switch was really done. The number of shoppers in the drawing who notice
(1 of 8) is only a sketch, not a figure from the study. The smiling man stands at the end of the aisle for about 2 seconds.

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
