# The Man Who Sold the Eiffel Tower (S-492)

**Newest file:** `video-v2.mp4` (version 2): 1080 × 1920, 62 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-491.

## What changed in version 2

On the feedback in https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8067309305:

- New background music: soft piano over a quiet pad, without drums or accordion, and much softer (23 dB under the voice).
- The voice has the demo video's settings again: speed 0.93 instead of 1.08, with the demo's slight room sound.
- Sound effects are softer too. The pictures are the same, moved along with the slower voice.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide for every next video.
- `still-v1.jpg`: one frame (it shows the hidden man). `overview-v2.jpg`: a frame every 1.6 seconds.
- `source-v2/`: the scripts that made version 2. `source/`: those of version 1.

## Script

The script from the request, spoken in full, without cuts.

## Where everything comes from

- **Drawings, music and sound effects:** made for this video, by code. No stock pictures, samples or recordings.
- **Voice:** computer voice Kokoro 82M v1.0, `af_heart`, Apache 2.0 licence (commercial use allowed).
- **Lettering:** Patrick Hand and Gochi Hand, SIL Open Font License 1.1.
- **Facts:** checked in search results only (Mental Floss, The Hustle, Smithsonian Magazine), not in the full articles.
  Sources differ on whether the second sale brought in money; the script doesn't say that it did.

## Making it again

Put `source-v2/` in a folder `src/` with an empty `out/` beside it, and the Kokoro files in `../m/` as `k.onnx` and `v.bin`.
Run `voice.py`, `warp.py`, `sound.py` and `render.js` (needs Playwright). Join `out/fr/%04d.jpg` (24 fps) and
`out/mix.wav` with ffmpeg.
