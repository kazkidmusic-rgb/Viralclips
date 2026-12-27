# S-593: 10 Mind Tricks Your Brain Plays on You, version 2

`video-v2.mp4`: 11:58, 1920x1080, 24 fps, 77 MB. Version 1 stays in this folder for comparison. The thumbnail is unchanged (`thumbnail-v1.jpg`).

## Changed since version 1 (Lui's review)

**#8, gray squares (3:00 to 3:50).** The two squares now come first, without labels. The voice only asks which one looks lighter. After 7.2 seconds the direction of the effect, Edward Adelson's study and the equality test follow.

**#5, the drawn mouth (6:50 to 7:13).** Voice and picture now say that this is an illustration and not a tested experiment, and that you may not notice the effect here. The order (sound only, then sound with the mouth) is the same.

**#1, the passes (10:56).** The voice now says the answer, with subtitles and nine balls on screen. The passes were counted again in the scene itself: nine for yellow, eight for blue. The replay without marks is the same.

**Description.** Every chapter starts at the number card of its trick. The makers of the chessboard photo's production and lighting are named, and the cropped CC BY-SA photos keep their own licence.

### Every changed sentence

| Trick | Version 1 | Version 2 |
|---|---|---|
| 8 | (no question before the explanation) | Which of these two gray squares looks lighter to you? |
| 8 | Edward Adelson studied how the organization of an image affects judgments of brightness. The same patch can take on a different appearance when the surrounding pattern changes. | Edward Adelson studied how the organization of an image affects judgments of brightness: the same patch can take on a different appearance when the surrounding pattern changes. |
| 5 | We'll use a drawn mouth and a computer voice. | Our drawn mouth and computer voice are only an illustration, not a tested speech experiment. |
| 5 | Your experience may differ with the speaker, the sound and the viewing conditions. | You may not notice it with our drawing, because it also depends on the speaker, the sound and the viewing conditions. |
| 1 | (answer only on screen) | The yellow team made nine passes. |

All other sentences are the same as in version 1.

## Measured again in the finished MP4 (Playwright, `source/mindtricks.spec.js`, 5 of 5; pictures in `review-v2/`)

| Trick | Result |
|---|---|
| 9 circles | Both centre circles 184 x 184 pixels during the question; moved together again equal |
| 8 gray squares | 139, 139, 139 for both, in all four moments |
| 7 flash | One frame long, 40 x 130 pixels, exactly above the marker |
| 4 color words | Same 8 colors, same order, 6.9 s for each row |
| 5 syllable | Six times the same recording, three without and three with the mouth (match 0.998 or better) |
| 2 street, 1 passes | Replay and first watch are the same scene, compared picture by picture |

**Time to answer:** circles 12.0 s, grays 7.2 s, flash 9.6 s, change 12.3 s, passes 5.2 s.

- Texts: 264 checked, none on the logo or outside the margins.
- Sound: -16.2 LUFS, LRA 7.9, peak -3.0 dBFS. No black gaps.
- Speech recognition heard all changed sentences right.

## Not checked

- Nobody has listened to it. The owner should do that: the names, the two voices in trick 10 and the syllable in trick 5.
- Whether the effects in #5 and #7 work in this drawing differs per person and has to be tried.
