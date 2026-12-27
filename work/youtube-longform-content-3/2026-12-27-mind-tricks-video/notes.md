# S-593: 10 Mind Tricks Your Brain Plays on You, version 1

`video-v1.mp4`: 11:43, 1920x1080, 24 fps, 76 MB. Narration v3; only the recording sentence of trick 5 is different ("We'll use a drawn mouth and a computer voice."). First video made fully with the [production kit](../style/production-kit/README.md). All demonstrations are new drawings and sounds.

## Measured in the finished MP4 (Playwright, `source/mindtricks.spec.js`, 5 of 5; pictures in `review-v1/`)

| Trick | Result |
|---|---|
| 9 circles | During the question both centre circles are 184 x 184 pixels. Moved together: again equal |
| 8 gray squares | Both 139, 139, 139 (drawn 140), with the surroundings, covered, together and with the surroundings back |
| 7 flash | One frame long, 40 x 130 pixels, exactly above the marker. Never full screen |
| 4 color words | Same 8 colors, same order, 6.9 s for each row |
| 5 syllable | Six times the same recording, three without and three with the mouth (match 0.998 or better, level within 0.1 dB) |
| 2 street, 1 passes | Replay and first watch are the same scene (compared picture by picture; in the street the first 3.2 s, before the marks appear) |
| 10 two voices | Left and right are separate; mono is explained in picture and voice |

**Time to answer before anything is given away:** circles 12.0 s, grays 7.1 s, flash 9.5 s, change 12.3 s, passes 4.3 s. Trick 5: 7.6 s between the last syllable and the name of the effect (5.1 s after the question); what the mouth and the sound really were comes 34 s after the last syllable.

## Other checks

- Texts: 257 checked, none on the logo or outside the margins. Every text at least 1.7 s, nearly all 2 s or more; number cards 3.8 s, photo 3.5 s.
- Thumbnail: both centre circles 132 x 132 pixels; readable at phone size.
- Sound: -16.1 LUFS, LRA 8.1 (larger because of the listening tests), peak -1.9 dBFS. No black gaps.
- Speech recognition heard the sentences right, except some names (Sejnowski, Chabris) and a few small word endings (produced/produce, continued/continue), which are right in the script and the phonemes. Words with two pronunciations checked; "separate" and "use" were wrong and were recorded again.
- During the tests the picture stands still on purpose. In the explanations the explorer points things out.
- Photos: ten, all free, every one opened and marked as an example on screen. The chessboard photo from the script stage was too small and was replaced. See `credits.md`.

## Not checked

- Nobody has listened to it. The owner should do that: the names, the two voices in trick 10 and the syllable in trick 5.
- The McGurk effect and the flash-lag effect are not the same for everybody; whether they work in this drawing has to be tried by people.
