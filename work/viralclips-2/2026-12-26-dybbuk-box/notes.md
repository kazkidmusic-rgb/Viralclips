# The World's Most Haunted Box Was a Made-Up Story (S-559)

**Newest file:** `video-v3.mp4` (version 3): 1080 × 1920, 62 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-498.

## Version 2

At the owner's request (clear explanation, clearer acting-out): the narration now follows the seller from the sale to the admission; most scenes are new or extended.

## Version 3

Chosen from the joint review (S-575, option A): new first sentence as a cold open over pieces of later scenes; the incidents are attributed to the seller.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
  `preview-v1.gif`: a short moving preview without sound.
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The dybbuk comes from Jewish folklore, so no religious symbols are used as something scary. The curse is marked as a claim and then as invented.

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
