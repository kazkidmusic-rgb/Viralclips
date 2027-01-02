# Cicada 3301: The Internet's Strangest Puzzle (S-531)

**Newest file:** `video-v2.mp4` (version 2): 1080 × 1920, 62 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-498.

## Version 2

After the review of version 1 the narration was rewritten as a step-by-step story and all scenes were redrawn with one recurring solver and detailed places. Steps checked against [Boxentriq](https://www.boxentriq.com/code-breaking/cicada-3301-first-puzzle-walkthrough), [Rolling Stone](https://www.rollingstone.com/culture/culture-news/cicada-solving-the-webs-deepest-mystery-84394/6/) and [Wikipedia](https://en.wikipedia.org/wiki/Cicada_3301) through search results; the pages themselves could not be opened from here.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
  `preview-v1.gif`: a short moving preview without sound.
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

The insect, codes and on-screen lines are invented for this film; the real puzzle images are not copied. "14 cities" follows the
sources in the draft (about 14). The possible makers are shown as guesses.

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
