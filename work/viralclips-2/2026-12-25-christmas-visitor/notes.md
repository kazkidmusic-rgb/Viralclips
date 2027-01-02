# The Christmas Visitor (S-493)

**Newest file:** `video-v2.mp4` (version 2): 1080 × 1920, 62.4 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-492.

## What changed in version 2

On the feedback in https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8067802370:

- A dark figure now walks up the roof and leaves the footprints. At the top it turns and looks at the viewer.
- Scarier sounds: growls, whispers, breathing, nails on the door, cracking as the face changes, and a stronger scare at
  the end. The music and the voice are the same, and so are all the other pictures.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v2.jpg`: one frame. `overview-v2.jpg`: a frame every 1.5 seconds (it shows the ending).
- `source-v2/`: the scripts that made version 2. `source/`: those of version 1.

## Script

The script from the request, spoken in full, without cuts.

## Where everything comes from

- **Drawings, music and sound effects:** made for this video, by code. No stock pictures, samples or recordings.
- **Melody:** "Silent Night" (Franz Xaver Gruber, 1818, public domain), turned into a minor key and played by code.
- **Voice:** computer voice Kokoro 82M v1.0, `af_heart`, with the demo video's settings. Apache 2.0 licence (commercial
  use allowed).
- **Lettering:** Patrick Hand and Gochi Hand, SIL Open Font License 1.1.

## Making it again

Put `source-v2/` in a folder `src/` with an empty `out/` beside it, and the Kokoro files in `../m/` as `k.onnx` and `v.bin`.
Run `voice.py`, `timing.py`, `sound.py` and `render.js` (needs Playwright). Join `out/fr/%04d.jpg` (24 fps) and
`out/mix.wav` with ffmpeg.
