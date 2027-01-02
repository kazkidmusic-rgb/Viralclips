# A 30-second demo video in drawing style (S-491)

**Newest file:** `video-v1.mp4` (version 1, first delivery): 1080 × 1920, 29.5 seconds, 24 frames per second, H.264 and AAC.
It belongs to the project Viralclips, feature Demo video.

- `still-v1.jpg`: one frame. `overview-v1.jpg`: one frame per second.
- `source/`: the scripts that made it.

## Script

My daughter draws the same man every night. On Monday, he stood at the edge of the woods. On Tuesday, he was at our
gate. On Wednesday, he was at our front door. I told her, he isn't real. She said: "He told me you'd say that." Last
night's drawing was her own bedroom. She was in it, fast asleep. But it was drawn from inside the wardrobe. I asked her
why she drew it. She whispered: "I didn't."

## Where everything comes from

- **Story, drawings, sound effects and music:** made for this video, by code. No stock pictures, samples or recordings.
- **Voice:** computer voice Kokoro 82M v1.0, voice `af_heart`, Apache 2.0 licence (commercial use allowed).
- **Lettering:** Patrick Hand (subtitles) and Gochi Hand (weekdays), SIL Open Font License 1.1.

## Making it again

Put the files of `source/` in a folder `src/`, and the Kokoro files `kokoro-v1.0.onnx` and `voices-v1.0.bin` in `m/` as
`k.onnx` and `v.bin`; make a folder `out/`. Then run from the folder above: `voice.py`, `timing.py`, `render.js` (needs
Playwright), `sound.py`. Join `out/fr/%04d.jpg` (24 fps) and `out/mix.wav` with ffmpeg (loudness -15 LUFS).
