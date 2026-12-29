# Final check

File: `video.mp4` (v2, after the correction request) · SHA-256 `39ee8d5ff7e43569826877504bc0b410f31032645f1550e2241dbb09e4fc19be` · 79.21 s · 1901 frames · 24 fps · 1920×1080. Everything was checked by Claude, on this exact file unless it says otherwise.

| Point | Result | Evidence |
|---|---|---|
| 1. Sizes and depth | good | Stills of every scene; figure on the bench, spades in the hands. The figure's drawn size was not compared with a source |
| 1. Text on paper | good | Large papers have readable text and are marked as drawn examples |
| 2. Movement | good | v1: 159 half-second pictures of the whole video, and 112 pictures at 0.2 s steps of all transitions and most movements. v2: 37 pictures at 0.2 s steps of the two changed scenes and the joins with the scenes next to them |
| 2. Visitors and tent | good | They walk behind the pole and disappear behind the cloth |
| 2. Text | good | 64 texts checked for logo and margins, 0 to look at; no texts cover each other in 137 moments |
| 2. Still or empty picture | good | One still part, 0:37.5 for 5.1 s: the newspapers, left as the brief says. No black or nearly empty parts |
| 3. Music | good (measured) | No sudden step left at 0:18; music under the voice about -38 to -43 dB, measured in 0.5 s steps before the master gain. Origin and licence of the music: **not checked**, the folder has no information about it |
| 4. Voice | good (measured) | All 12 sentences between -25.8 and -24.0 dB before the master gain |
| 4. Pauses | good | One pause over 1.5 s: 4.5 s at the logo and number card |
| 4. Picture and words | good | Compared with the sentence times in `vo.json` |
| 4. Subtitles | not checked | There is no subtitle file in this test |
| 5. Story | not changed | The script and voice were ready; facts were not researched again |
| 6. Sound | measured only | **Nobody has listened to it** |
| 7. End screen | good | 0.8 s fade, complete from about 1:11.7 until 1:19.2 (7.5 s). The owner places the buttons in YouTube Studio |

## Measurements

| Check | Result | Limit |
|---|---|---|
| Decode errors | 0 | 0 |
| Loudness | -16.2 LUFS (LRA 4.2 LU) | -17 to -15 |
| Peak | -2.9 dBFS | at most -2 |
| Flashes in any second | 3 (at 0:01, 0:03 and 0:04); red 0 | at most 3 |
| Text and margins (Playwright) | 2 of 2 tests passed | all |

## Faults

See `faults.md`: five faults, all found before the first export and repaired in v1. The two requested changes are in v2.

## v2 compared with v1

- Only pictures inside the two changed scenes (0:26.9–0:45.0) differ. All pictures outside them are identical after decoding (hash per picture).
- The sound is identical (same hash of the audio stream).
- All measured checks were run again on v2; the numbers above are from v2. The music and voice levels in rows 3 and 4 were measured on the mix that both versions use.
