# The Case America Couldn't Let Go (S-516)

**Newest file:** `video-v1.mp4` (version 1): 1080 × 1920, 68 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-498.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The tone is calm on purpose: neither shooting is shown, there is no blood, no weapon and no gunshot sound, nobody is drawn
recognisably, and the smiling man is left out because real people died. No living person or organisation is accused. The second
investigation is the House Select Committee on Assassinations (1979); in 1982 the National Academy of Sciences found that the sound
evidence doesn't support a second gunman, and a 2001 study disputed that again. The script was checked against search results from
the National Archives, the National Academies and History. The two book covers, the file card, the sound wave and the board are
invented drawings, not real documents.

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
