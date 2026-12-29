# Filled-in check, version 2 (after the correction)

File: `video.mp4` (made as video-v2.mp4), SHA-256 `32c71bb192ce80a7a29e6d271ca41d45b796dbc12945fa2f0d0c10741b495629`, 79.21 s, 1901 frames, 1920x1080, 24 fps. Checked by Claude, with `qa.sh` and by looking at pictures. Nobody listened.

| Point | Result | Proof |
|---|---|---|
| 1. Sizes and depth | good | Version 1: whole video in pictures every 0.5 s. People fit upright through the tent opening; papers have readable text; drawn papers are labelled as drawn. Real sizes were not looked up |
| 2. Movement | good | Version 1: steps of 0.1–0.25 s at the opening, every scene change, both diggers, the queue, the carving, filling and emptying the hole, the magnifying glass, the timeline and the ending. Shovels stay in the hands, the chisel touches the head |
| 2. Consequences of actions | not applicable | Nobody falls or stays outside long |
| 3. Music | good, measured only | No jump left between the parts; music under the voice is about 15 dB below it. Origin and rights of the music: not checked, no information in the folder |
| 4. Voice and picture | good, partly checked | All 12 sentences between -19.3 and -18.2 dB. Scene texts, years and names fit the text in vo.json. The only pause over 1.5 s is the number card (0:02.8, 4.5 s). Subtitles: not checked, none supplied. No speech recognition was run |
| 5. Story | good | Read from vo.json; the words were fixed |
| 6. Honest about sound | good | Everything about sound is measured, nothing was listened to |
| 7. End screen | good | 0.8 s fade; all three places complete from about 1:11.7, 7.5 s long. The owner puts the buttons on the places in YouTube Studio |

## Measured (qa.sh on this exact file)

| Check | Result |
|---|---|
| Frames / decode errors | 1901 / 0 |
| Text off the logo and inside the margins (Playwright) | 64 texts, 0 to look at; 2 of 2 tests passed, thumbnail included |
| Texts that cover each other | none in 137 moments |
| Nearly empty picture over 1 s | none in 317 pictures |
| Black picture | none |
| Still picture | 0:37.5, 5.1 s: the newspapers, as approved |
| Loudness / range / peak | -16.2 LUFS / 4.4 LU / -2.9 dBFS |
| Most flashes in a second | 3 (limit 3), red 0 |

The found faults are in `faults.md`.

## What was checked again in version 2

- Every measured check in the table above was run on version 2.
- The two changed scenes and their transitions to the scenes next to them were looked at in steps of 0.1 to 1 s.
- The sheet now says "Carved from gypsum" and the line fits on it. The red frame starts at 0:37.3; it was 0:36.8.
- All other frames are the same as in version 1: comparing the decoded frames gave 371 different frames of 1901, all between 0:26.9 and 0:43.6, inside the two changed scenes. The sound is identical.
