# S-593 · 10 Mind Tricks Your Brain Plays on You: video version 4

`video-v4.mp4`: 12:05, 1920x1080, 24 fps, 75 MB. Based on version 3, with the corrections from Lui's review.

## What changed
- **Warning first:** at 0:32 a still screen names the three numbers with flashes or movement. The number cards of #7, #4 and #3 stay longer and show the time to skip to: 4:25, 7:55 and 8:53. The description has the same times.
- **Score:** the 1-1 in the rules is marked EXAMPLE and goes back to 0-0. Every score screen says when the point goes to the brain and when to the viewer. The end shows question marks, not a made-up score.
- **Fair choices:** #9 offers left, right or neither. #8 asks "A, B, or neither?" on screen. #7 gives the brain the point for behind and for ahead.
- **#5:** "Full screen, phone sideways" and "Slowly closer. Stop when the dot is gone."
- **#1:** "The same moment, replayed".
- **Credits:** Nolanus and Danny B. are named at #8, next to che. All photos were cropped and resized.
- **Three spoken sentences** differ from narration v8:

| Version 8 | Now |
|---|---|
| Left, or right? | Left, right, or neither? |
| Did you see it ahead? Point for your brain. | Did you see it behind, or ahead? Point for your brain. |
| Tell us in the comments, and be honest about the penguin. | Tell us in the comments. |

## Measured in the finished MP4
- **All ten tricks passed again** (Playwright, pictures and `measured.json` in `review-v4/`): #9 both circles 184 x 184 pixels, #8 both squares 119, 119, 119, #7 one picture per second, #6, #4 and #2 still during the test, #1 14 passes.
- **Text:** 315 texts, none touches the logo or the margins.
- **Sound:** -16.8 LUFS, peak -2.9 dB. Speech recognition found all sentences.
- **Flashes, all 17,393 pictures:** at most 3 in any second, and the limit is 3. At most 1 red flash. Measured twice, on pictures 128 and 480 pixels wide, with the same maximum. The places with 3 are the logo intro, the spiral at #4 and the number cards of #9, #8, #2 and #1. The blinking room at #3 stays at 2.

## Limits
- The flash check is our own program after the W3C definition. It isn't a certified test, and the video doesn't claim to be safe for everyone.
- The logo intro comes before the warning. It is the fixed intro of the channel, so it wasn't changed.
- Nobody has tried the tricks or listened to the sound yet. The measurements show that the pictures are right, not that every viewer sees the effect.
