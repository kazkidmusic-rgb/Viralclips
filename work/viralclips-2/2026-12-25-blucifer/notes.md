# The Cursed Blue Horse (S-510)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 63 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-506.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The artist is Luis Jimenez, who died on 13 June 2006; the statue was unveiled on 11 February 2008. Out of respect the accident is
not shown: only his empty workshop, a covered statue, a lamp and a candle. The smiling man is left out on purpose. The tunnels,
the painting with the eye and the curse only show what people believe. The script was checked against search results from Slate /
Atlas Obscura, Colorado Public Radio and The Colorado Sun. The horse is our own drawing, not a copy of the statue. The only scare
comes after the last word.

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
