# Is the Earth Really Flat? (S-517)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 66 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-498.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The flat disc, the curtain, the retouched photo and the ice wall only show what believers say; the video ends clearly with a nearly
spherical Earth. The script was checked against search results from the American Physical Society and OpenStax Astronomy (Eratosthenes,
around 240 BC, and the round shadow during lunar eclipses). No source was found for the ice wall belief itself. Two cities alone could
also fit a flat Earth with a nearby Sun, so three are drawn. The cities, shadow lengths and angles are only examples. The smiling man
stands on top of the ice wall for about 2 seconds.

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
