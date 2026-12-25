# The Man Who Sold the Eiffel Tower (S-492)

**Newest file:** `video-v1.mp4` (version 1, first delivery): 1080 × 1920, 58.7 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-491.

- `caption.md`: title and caption for posting. `../style.md`: the style guide for every next video.
- `still-v1.jpg`: one frame (it shows the hidden man). `overview-v1.jpg`: a frame every 1.5 seconds.
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

## Where everything comes from

- **Drawings, music and sound effects:** made for this video, by code. No stock pictures, samples or recordings.
- **Voice:** computer voice Kokoro 82M v1.0, `af_heart`, Apache 2.0 licence (commercial use allowed).
- **Lettering:** Patrick Hand and Gochi Hand, SIL Open Font License 1.1.
- **Facts:** checked in search results only (Mental Floss, The Hustle, Smithsonian Magazine), not in the full articles.
  Sources differ on whether the second sale brought in money; the script doesn't say that it did.

## Making it again

Put `source/` in a folder `src/` with an empty `out/` beside it, and the Kokoro files in `../m/` as `k.onnx` and `v.bin`.
Run `voice.py`, `timing.py`, `sound.py` and `render.js` (needs Playwright). Join `out/fr/%04d.jpg` (24 fps) and
`out/mix.wav` with ffmpeg.
