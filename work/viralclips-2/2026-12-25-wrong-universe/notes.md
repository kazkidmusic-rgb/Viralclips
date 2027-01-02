# Memories From Another Universe (S-514)

**Newest file:** `video-v2.mp4` (version 2): 1080 × 1920, 61 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-498.

## What changed in version 2

On the feedback in https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8078204208:

- Nelson Mandela is now drawn as a Black man with white hair, in the news, the newspapers, the funeral, the timeline and his
  release, where he walks to the crowd with his right fist raised. In version 1 he was wrongly drawn with light skin.
- The invented yellow animal is gone. The tail is now shaped like Pikachu's: a lightning bolt, brown at the base, yellow to the
  tip, next to the version with a black tip that people remember. The whole character isn't drawn, because it is protected.
- The other people have different skin tones. The voice, music, sounds and timing are the same.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v2.jpg`: one frame. `overview-v2.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source-v2/`: the scripts that made version 2. `source/`: those of version 1.

## Script

The script from the request, spoken in full, without cuts.

The script was checked against search results from the Cleveland Clinic, the University of Chicago and Psychological Science. They
confirm the shared false memories (Mandela, the tail), but there is no single agreed explanation for why whole groups share them.
Nelson Mandela is a simple drawing, not traced from a photo. His white hair and raised fist, and the shape of the tail, were checked
against search results too; his suit wasn't. SNACKO is an invented brand, and the newspapers are invented too. The smiling man stands in the purple street
for about 2 seconds. "Pikachu" has a pronunciation fix in names.json.

## Where everything comes from

- **Drawings, music and sound effects:** made for this video, by code. No stock pictures, samples or recordings.
- **Melody:** written for this video and played by code.
- **Voice:** computer voice Kokoro 82M v1.0, `af_heart`, with the demo video's settings. Apache 2.0 licence (commercial
  use allowed).
- **Lettering:** Patrick Hand and Gochi Hand, SIL Open Font License 1.1.

## Making it again

Put `source-v2/` in a folder `src/` with an empty `out/` beside it, and the Kokoro files in `../m/` as `k.onnx` and `v.bin`.
Run `voice.py ../m`, `timing.py`, `sound.py` and `render.js` (needs Playwright). Join `out/fr/%04d.jpg` (24 fps) and
`out/mix.wav` with ffmpeg, at -15 LUFS.
