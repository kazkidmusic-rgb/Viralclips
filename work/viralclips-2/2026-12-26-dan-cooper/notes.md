# The Man Who Vanished From a Plane (S-527)

**Newest file:** `video-v4.mp4` (version 4): 1080 × 1920, 67 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Animated video. Follow-up to S-498.

## Version 2

After the review of version 1: FBI agents wear FBI jackets and caps, and more is acted out (the note handed to a flight attendant, the money being brought, Cooper alone in the cabin, the jump up close, a search with a dog and a helicopter).

## Version 3

At the owner's request (clear explanation, clearer acting-out): the narration was rewritten as a step-by-step story, with new scenes for the ticket desk, tying on the money, the two possible endings and the closed file.

## Version 4

Chosen from the joint review (S-575, option A): new first sentence as a cold open over pieces of later scenes; new title.

## Files

- `caption.md`: title and caption for posting. `../style.md`: the style guide it follows.
- `still-v1.jpg`: one frame. `overview-v1.jpg`: a frame every 1.7 seconds (it shows the ending).
- `source/`: the scripts that made it.

## Script

The script from the request, spoken in full, without cuts.

One correction, agreed in the draft: "more than eight years later" instead of "nine years later" (the money was found on 10 February
1980: HistoryLink, KIRO 7). The amount and the four parachutes come from the FBI's page. The visible serial number is invented.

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
