# The Moon Studio (S-508)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 61 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-506.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The film studio only shows the conspiracy theory; the video ends with the real landing. The script was checked against search
results from Royal Museums Greenwich, History, Sky at Night Magazine and NASA JPL (the reflectors on the Moon). The Moon photos
on the board are drawings made for this video, not real photos. Astronauts have closed visors and are nobody in particular. The
smiling man stands at the right side of the studio for about 2 seconds.
After the build the audio was lowered by 0.6 dB (`ffmpeg -af volume=-0.6dB`, picture copied) to keep the peaks clear of the limit.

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
