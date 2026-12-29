# Final check of the test piece, v3

- File: `out/video.mp4` (made as `src/video-v3.mp4`)
- SHA-256: `e6fc23e9c4d49d9409850dd2a7184cb58ddfa087dfc93d4c9ffa57dce991b4e6`
- 79.21 s, 1901 frames, 24 frames per second, 1920x1080

| Done means | Limit | Measured |
|---|---|---|
| Decode errors | 0 | 0 |
| Loudness | -17 to -15 LUFS | -16.2 LUFS |
| Peak | at most -2 dBFS | -2.8 dBFS |
| Flashes in any second | at most 3 | 3 |
| Text off the logo and inside the margins | 0 faults | 64 texts checked, 0 to look at |
| Texts that cover each other | none | none among the moments checked |

## The eight points

Everything was checked by Claude. Lui has not checked this file yet.

| Point | Result | Evidence |
|---|---|---|
| 1. Sizes and depth | **good** | Looked at. The figure lies on the bench (v1: about 30 pixels above it). People go into the tent through its open side. The enlarged report is in a frame. The size of the figure compared with the people was not checked against a source. |
| 2. Movement | **good** | One picture every 0.5 s of the whole video. The cuts and movements every 0.2 s (most in v1; the opening logo and the timeline in v2), and the changed scenes again every 0.25 s in v2. In v3 the two changed scenes were looked at in steps of 0.1 to 0.25 s, and every picture outside them is identical to v2. Both spades stay in the hand. The newspapers stand still from 0:37.5 to 0:42.6, as in the approved piece. That starts 0.5 s later than before, because the red frame now comes later. |
| 3. Music | **good, measured only** | Music under the voice is between -42 and -39 dB in every sentence, with no step at 0:18. The brief says the music is ready; its source and licence were **not checked**. |
| 4. Voice, subtitles, picture | **good, measured only** | The sound is identical to v2. Sentences in the finished mix are between -19.4 and -18.2 dB. The one pause over 1.5 s (0:02.8, 4.5 s) is the logo and the number card. Pictures and labels match the script times. Subtitles were **not checked**: there is no subtitle file. |
| 5. Story | **good** | Dates on screen match the spoken text: carved and buried in 1868, found in October 1869, newspapers in December 1869. |
| 6. Honest about sound | **good** | Nobody has listened to this file. Everything about sound is measured. |
| 7. End screen | **good** | Soft change of 0.8 s from 1:10.8. All three places are complete from about 1:11.6 to 1:19.2, more than 5 s. The owner places the buttons in YouTube Studio. |
| 8. Faults | **good** | See `faults.md`. |

## Full output of every measured check

```
frames 1901, decode errors 0
Running 2 tests using 1 worker


  ✓  1 media.spec.js:14:1 › thumbnail: right size, and a picture at phone size (371ms)
64 texts checked, 0 to look at
  ✓  2 media.spec.js:23:1 › video: text stays off the logo and inside the margins (65ms)

  2 passed (965ms)
[freezedetect @ 0x55af15b30c80] lavfi.freezedetect.freeze_start: 37.5
[freezedetect @ 0x55af15b30c80] lavfi.freezedetect.freeze_duration: 5.125
    I:         -16.2 LUFS
    LRA:         4.3 LU
    Peak:       -2.8 dBFS
file video-v3.mp4  sha256 e6fc23e9c4d49d9409850dd2a7184cb58ddfa087dfc93d4c9ffa57dce991b4e6
79.21 s, 1901 frames, 24 fps, voice starts 3.25 s into the video

## Pauses in the voice track longer than 1.5 s (the kind is a guess: a person decides whether each one belongs there)
0:02.8  4.5 s  number card  after: 

## Texts that cover each other
137 moments with text checked, one every 12 frames or closer, from 0:00.5 to 1:15.5
none among the moments checked

## Nearly empty picture for longer than 1 s (rough screen, 4 pictures a second)
none in 317 pictures
1901 3 0
{"width": 1920, "frames": 1901, "limit": "at most 3 flashes in any second", "most_flashes_in_a_second": 3, "most_red": 0, "seconds_with_2_or_more": [0, 1, 3, 4, 7, 8], "seconds_with_3": [1, 3, 4], "seconds_with_red": []}
```
