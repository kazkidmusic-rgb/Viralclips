# The Viraltok style

How every video looks and sounds, so that people recognise it. First used in S-491 (demo) and S-492 (Eiffel Tower).

## The mark, in every video

1. **The red pencil.** The video opens with the hand in the red sleeve sketching the first picture. The voice starts at once.
2. **The hidden man.** The smiling man with the hat from the demo is hidden once, small, for about 2 seconds. Never talk
   about him in the video; the caption asks whether people spotted him.
3. **The signature.** "Viraltok" in red handwriting, underlined, small at the top left all the time. At the end the pencil
   writes it large. Lettering: Patrick Hand with a little extra space (in Gochi Hand the "lt" reads as an "H").

## Drawing

- Pencil on cream paper, loose double lines, shading with slanted strokes, darker towards the edges.
- Colours: paper `#eee7d8`, pencil `#26262b`, red `#b3362c` as the main accent. Small touches only: yellow `#d9a520`,
  ochre `#b98a2c`, blue `#4a6684`.
- Lines are redrawn 8 times a second, so nothing stands still. Most scenes sketch themselves in within half a second.
- Night scenes get a cool grey-blue tint and denser shading; warm rooms get a yellow one.
- People: large round eyes, simple faces, white round hands. Each main character has one thing you know them by.
- Words in the picture: red, in Gochi Hand, three words at most.

## Format

- 1080 × 1920, 24 frames per second. A new scene every 2 to 6 seconds.
- Subtitles: Patrick Hand, white with a thick dark edge, 2 to 5 words at a time, at a height of about 1500 of 1920.
- The hook comes in the first 2 to 3 seconds, the twist near the end, then the signature.

## Sound

- Voice: always the voice of the demo video, with the same settings: Kokoro `af_heart` (Apache 2.0 licence), speed 0.93,
  with the same slight room sound. Never speed it up to fit a script; shorten the script instead.
- Background music is soft and calm, never busy: no drums, no accordion. About 23 dB under the voice.
- Effects are made for each video and stay about 15 to 18 dB under the voice while it speaks. In a horror video they are
  properly scary (growls, whispers, breathing, scratching) and come forward in the pauses, with one scare at the end.
- Show what the voice tells: if someone walks, the viewer sees them walk.
- Loudness about -15 LUFS.

The newest drawing and sound code is in `2026-12-25-santa-camera/source/`: `engine.js` (pencil, paper, hidden man,
subtitles), `common.js` (signature, people, presents, camera pictures) and `sfx.py` (music box, scary sounds, mixing).
